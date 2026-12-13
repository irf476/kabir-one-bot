"""
Login / secure connection flow — Dhan + CoinDCX (12 Dec 2026).

Siddhant:
* Customer ka paisa uske apne account mein. Bot password/OTP kabhi nahi
  leta. Customer khud broker/exchange par API token/key banata hai,
  withdrawal permission OFF rakhta hai, phir secure vault mein deta hai.
* Secret chat/file/log/repr mein kabhi nahi. Production vault:
  AES-256-GCM per-customer data key, KMS/HSM master key, DB mein sirf
  ciphertext + nonce + key version. Yahan interface + in-memory demo
  vault hai; asal KMS server phase mein lagega (kharcha manzoori se).
* Token jaanch read-only endpoint se: Dhan GET /v2/fundlimit,
  CoinDCX POST /exchange/v1/users/balances (signed). Jaanch safal =
  connection working. Order isse alag gate hai (consent + subscription
  + empanelment/Algo ID + static IP).
* Dhan order placement/modify/cancel par whitelisted static IP
  anivarya hai. Session: Dhan access token ki expiry customer set
  karta hai; expiry par Auto band + re-login maang. CoinDCX key
  jab tak customer revoke na kare; har call par timestamp signature.
"""
from __future__ import annotations
import datetime, hashlib, hmac, json, urllib.request, urllib.error

IST = datetime.timezone(datetime.timedelta(hours=5, minutes=30))

class VaultEntry:
    """Ek customer ka encrypted credential record (design)."""
    def __init__(self, customer_id, broker, ciphertext_ref, key_version,
                 withdrawal_disabled, static_ip_whitelisted, expires_at=None):
        self.customer_id = customer_id
        self.broker = broker
        self.ciphertext_ref = ciphertext_ref  # DB/KMS reference, secret nahi
        self.key_version = key_version
        self.withdrawal_disabled = withdrawal_disabled
        self.static_ip_whitelisted = static_ip_whitelisted
        self.expires_at = expires_at
    def __repr__(self):
        return ("VaultEntry(customer=%s,broker=%s,secret=***REDACTED***,"
                "withdrawal_disabled=%s,static_ip=%s,expires_at=%s)"
                % (self.customer_id, self.broker, self.withdrawal_disabled,
                   self.static_ip_whitelisted, self.expires_at))
    def order_gate(self, now=None):
        now = now or datetime.datetime.now(IST)
        reasons = []
        if not self.withdrawal_disabled:
            reasons.append("withdrawal permission ON hai — key reject")
        if self.broker == "dhan" and not self.static_ip_whitelisted:
            reasons.append("Dhan static IP whitelist nahi hai")
        if self.expires_at and now >= self.expires_at:
            reasons.append("token expire ho gaya — customer re-login kare")
        return {"allowed": not reasons, "reasons": reasons}

def _call(method, url, body=None, headers=None):
    data = json.dumps(body).encode() if body is not None else None
    h = {"User-Agent": "KabirOneBot/1.0", "Accept": "application/json"}
    if headers: h.update(headers)
    if data: h["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, method=method, headers=h)
    started = datetime.datetime.now(IST).isoformat()
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            raw = r.read()
            return started, r.status, raw.decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return started, e.code, e.read().decode("utf-8", "replace")
    except Exception as e:
        return started, None, "%s: %s" % (type(e).__name__, e)

def probe_dhan_without_token():
    """Asal endpoint bina token: auth raasta sahi hai iska saboot
    (401 DH-901 aana chahiye, order nahi lagta)."""
    out = []
    for path in ("/v2/positions", "/v2/fundlimit", "/v2/profile",
                 "/v2/orders"):
        t, st, txt = _call("GET", "https://api.dhan.co" + path)
        out.append({"endpoint": "GET https://api.dhan.co" + path,
                    "called_at_ist": t, "http_status": st,
                    "response": txt[:300]})
    t, st, txt = _call("POST", "https://api.dhan.co/v2/marketfeed/ltp",
                       {"MCX_COMM": [578779]})
    out.append({"endpoint": "POST https://api.dhan.co/v2/marketfeed/ltp",
                "called_at_ist": t, "http_status": st,
                "request_body": {"MCX_COMM": [578779]},
                "response": txt[:300]})
    return out

def probe_coindcx_private_without_key():
    import time
    body = {"timestamp": int(time.time() * 1000)}
    t, st, txt = _call("POST",
                       "https://api.coindcx.com/exchange/v1/users/balances",
                       body)
    return {"endpoint": "POST https://api.coindcx.com/exchange/v1/users/balances",
            "called_at_ist": t, "http_status": st, "request_body": body,
            "response": txt[:300],
            "matlab": "401 = private endpoint auth maang raha hai; "
                      "sahi key+signature par yahi call balance degi"}

def validate_dhan_token(client_id, access_token):
    """Token milne par read-only jaanch. Secret log nahi hota."""
    t, st, txt = _call("GET", "https://api.dhan.co/v2/fundlimit",
                       headers={"access-token": access_token,
                                "client-id": client_id})
    return {"broker": "dhan", "called_at_ist": t, "http_status": st,
            "connected": st == 200,
            "response_preview": txt[:300] if st != 200 else "fundlimit OK (rakam report mein nahi)"}

def validate_coindcx_key(api_key, api_secret):
    import time
    body = {"timestamp": int(time.time() * 1000)}
    raw = json.dumps(body, separators=(",", ":"))
    sig = hmac.new(api_secret.encode(), raw.encode(),
                   hashlib.sha256).hexdigest()
    t, st, txt = _call(
        "POST", "https://api.coindcx.com/exchange/v1/users/balances", body,
        headers={"X-AUTH-APIKEY": api_key, "X-AUTH-SIGNATURE": sig})
    return {"broker": "coindcx", "called_at_ist": t, "http_status": st,
            "connected": st == 200,
            "response_preview": txt[:300] if st != 200 else "balances OK (rakam report mein nahi)"}

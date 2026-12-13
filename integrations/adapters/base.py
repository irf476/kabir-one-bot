"""
Adapter base — har broker/exchange adapter isi taale ke andar chalega.

Taale (locks), code mein:
  * LIVE_ENABLED = False — live host par order bhejna code se band hai.
    Live chalu karna ek alag, likhit-approval wala badlaav hoga; koi env
    variable ya config flag isse nahi kholega.
  * Adapter default DISABLED hai. Asal (urllib) transport par demo
    chalu karne ke liye adhikaar record (OWNER/ADMIN/DEVELOPER role +
    approval ref) lazmi hai; mock/paper transport par spasht
    `enable_demo()` hi adhikaar-kadam hai. SUPPORT/AUDITOR/CUSTOMER
    demo chalu nahi kar sakte.
  * Credentials env se aate hain, code mein kabhi nahi likhe jate, log
    mein kabhi nahi jate. Credential na ho to network call hi nahi hoti.
  * Transport contract: (method, url, headers, body) ->
    TransportResponse(status, body, headers) ya purana (status, body)
    / (status, body, headers) tuple. Raw/signed request ke liye
    `request_raw()` hai (Binance jaisi signed query/form ke liye).
  * Jawab ki seema: MAX_RESPONSE_BYTES se bada jawab, galat JSON,
    timeout, network error ya unknown aakaar — kabhi success nahi;
    sthiti UNKNOWN/ERROR rahegi aur raw error/secret kahin nahi jayega.
  * Order ki teen sthiti alag hain: accepted (broker ne liya),
    filled (fill verify hua), protected (SL/objective leg verify
    hua). SENT ka matlab fill ya protection kabhi nahi.
"""

from __future__ import annotations

import json
import math
import os
import re
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from typing import Callable, Iterable, Optional

# Transport signature: (method, url, headers, body_dict_or_None) ->
# TransportResponse | (status, body) | (status, body, headers)
Transport = Callable[[str, str, dict, Optional[dict]], object]

MAX_RESPONSE_BYTES = 256 * 1024     # isse bada jawab = UNKNOWN, success nahi
MAX_STRING_CHARS = 500              # result mein string ki seema
DEMO_AUTHORITY_ROLES = ("OWNER", "ADMIN", "DEMO_OPERATOR", "DEVELOPER")

_SECRET_KEY_PARTS = (
    "secret", "password", "passwd", "otp", "token", "api_key", "apikey",
    "api-key", "authorization", "signature", "cst", "security-token",
    "security_token", "access-token", "access_token", "private",
    "credential", "cookie",
)
_BEARER_RE = re.compile(r"(?i)\b(bearer|basic)\s+\S+")
_SIGNATURE_RE = re.compile(r"(?i)(signature|api[_-]?key|secret|token|password)"
                           r"=[^&\s\"']+")


class LiveLockedError(Exception):
    """Live mode maanga gaya, lekin live code mein band/taala hai."""


class TransportError(Exception):
    """Transport ki surakshit galti — sirf code, raw detail kabhi nahi."""

    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code


@dataclass
class TransportResponse:
    """Transport contract: status + body + headers (IG session tokens
    headers mein aate hain, isiliye headers contract ka hissa hain)."""
    status: int
    body: dict = field(default_factory=dict)
    headers: dict = field(default_factory=dict)


def sanitize(value, secrets: Iterable[str] = (), _depth: int = 0):
    """Result/log ke liye surakshit copy: secret key/value redact,
    lambi string kaati, gehri/badi structure seemit. Raw broker jawab
    kabhi seedha bahar nahi jata."""
    secret_values = [s for s in secrets if s and len(str(s)) >= 4]
    if _depth > 6:
        return "***TRUNCATED***"
    if isinstance(value, dict):
        out = {}
        for i, (k, v) in enumerate(value.items()):
            if i >= 100:
                out["***TRUNCATED***"] = True
                break
            key = str(k)
            if any(part in key.lower() for part in _SECRET_KEY_PARTS):
                out[key] = "***REDACTED***"
            else:
                out[key] = sanitize(v, secret_values, _depth + 1)
        return out
    if isinstance(value, (list, tuple)):
        return [sanitize(v, secret_values, _depth + 1)
                for v in list(value)[:100]]
    if isinstance(value, str):
        text = value
        for secret in secret_values:
            if str(secret) in text:
                text = text.replace(str(secret), "***REDACTED***")
        text = _BEARER_RE.sub(r"\1 ***REDACTED***", text)
        text = _SIGNATURE_RE.sub(r"\1=***REDACTED***", text)
        return text[:MAX_STRING_CHARS]
    if isinstance(value, float) and not math.isfinite(value):
        return None
    if isinstance(value, (int, float, bool)) or value is None:
        return value
    return str(value)[:MAX_STRING_CHARS]


def parse_json_bytes(raw: bytes) -> dict:
    """Surakshit JSON parse. Bada/galat/non-object jawab TransportError
    dega — raw bytes error mein kabhi nahi jayenge."""
    if raw is None:
        raw = b""
    if len(raw) > MAX_RESPONSE_BYTES:
        raise TransportError("response_too_large")
    if not raw.strip():
        return {}
    try:
        parsed = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError, ValueError):
        raise TransportError("invalid_json")
    if isinstance(parsed, dict):
        return parsed
    if isinstance(parsed, list):
        return {"items": parsed}
    raise TransportError("unknown_response_shape")


def _read_limited(resp) -> bytes:
    raw = resp.read(MAX_RESPONSE_BYTES + 1)
    if len(raw) > MAX_RESPONSE_BYTES:
        raise TransportError("response_too_large")
    return raw


def _headers_dict(headers) -> dict:
    try:
        return {str(k): str(v) for k, v in dict(headers).items()}
    except Exception:
        return {}


def urllib_request_raw(method: str, url: str, headers: dict,
                       raw_body: Optional[bytes] = None,
                       timeout: float = 15) -> TransportResponse:
    """Asal network raw transport. Sirf tab chalta hai jab adapter
    adhikaar se demo-enabled ho AUR credentials maujood hon.
    Tests mein mock transport jata hai — asal call yahan se test
    mein kabhi nahi hoti."""
    req = urllib.request.Request(url, data=raw_body, method=method)
    for k, v in (headers or {}).items():
        req.add_header(k, v)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return TransportResponse(
                status=int(resp.status),
                body=parse_json_bytes(_read_limited(resp)),
                headers=_headers_dict(resp.headers))
    except urllib.error.HTTPError as exc:
        # HTTP error bhi jawab hai, lekin raw body kabhi bahar nahi:
        # galat/bada JSON ho to sirf status + error code rahega.
        try:
            body = parse_json_bytes(_read_limited(exc))
        except TransportError as terr:
            body = {"error_code": terr.code}
        return TransportResponse(
            status=int(exc.code), body=body,
            headers=_headers_dict(getattr(exc, "headers", {}) or {}))
    except TimeoutError:
        raise TransportError("timeout")
    except urllib.error.URLError as exc:
        # exc ki detail mein URL (signature samet) ho sakta hai —
        # sirf code rakho, raw kabhi nahi.
        raise TransportError(
            "timeout" if isinstance(getattr(exc, "reason", None),
                                    TimeoutError) else "network_error")
    except OSError:
        raise TransportError("network_error")


def urllib_transport(method: str, url: str, headers: dict,
                     body: Optional[dict]) -> TransportResponse:
    """JSON transport (purana signature, naya contract jawab)."""
    raw = json.dumps(body).encode() if body is not None else None
    hdrs = dict(headers or {})
    if raw is not None:
        hdrs.setdefault("Content-Type", "application/json")
    return urllib_request_raw(method, url, hdrs, raw)


def normalize_transport_result(result) -> TransportResponse:
    """Mock/asal dono jawab ek aakaar mein. Unknown aakaar, galat
    status ya non-dict body = TransportError (success kabhi nahi).
    Purana '_headers' body-jod bhi maanya hai (IG legacy mock)."""
    if isinstance(result, TransportResponse):
        status, body, headers = result.status, result.body, result.headers
    elif isinstance(result, (tuple, list)) and len(result) in (2, 3):
        status, body = result[0], result[1]
        headers = result[2] if len(result) == 3 else {}
    else:
        raise TransportError("unknown_response_shape")
    if isinstance(status, bool) or not isinstance(status, int) \
            or not (100 <= status <= 599):
        raise TransportError("unknown_http_status")
    if body is None:
        body = {}
    if isinstance(body, (bytes, bytearray)):
        body = parse_json_bytes(bytes(body))
    if isinstance(body, str):
        body = parse_json_bytes(body.encode())
    if isinstance(body, list):
        body = {"items": body}
    if not isinstance(body, dict):
        raise TransportError("unknown_response_shape")
    if len(json.dumps(body, default=str).encode()) > MAX_RESPONSE_BYTES:
        raise TransportError("response_too_large")
    headers = _headers_dict(headers or {})
    legacy = body.pop("_headers", None)
    if isinstance(legacy, dict):
        for k, v in legacy.items():
            headers.setdefault(str(k), str(v))
    return TransportResponse(status=status, body=body, headers=headers)


class AdapterBase:
    broker = "base"
    demo_host = ""
    live_host = ""            # sirf pehchan ke liye; istemal band hai
    LIVE_ENABLED = False      # <-- TAALA. Approval bina mat badlo.
    demo_modes = ("demo", "paper", "testnet")
    # False ho to asal transport par bhi order code se band hai
    # (paper virtual / India mock-only); adhikaar record wahan
    # lazmi nahi, kyunki network order ja hi nahi sakta.
    real_transport_order_possible = True

    def __init__(self, mode: str = "demo",
                 transport: Optional[Transport] = None) -> None:
        mode = str(mode or "").strip().lower()
        if mode == "live" or not self.LIVE_ENABLED \
                and mode not in self.demo_modes:
            raise LiveLockedError(
                "%s: mode '%s' band hai. Live order code mein taala hai; "
                "sirf demo/paper/testnet chal sakta hai." % (self.broker, mode))
        self.mode = mode
        self.enabled = False               # default DISABLED
        self._real_transport = transport is None
        self.transport = transport or urllib_transport
        self._authority = None             # {role, approval_ref} record
        self._permission_verified = False  # withdrawal OFF saboot
        self._permission_blocked = False

    # -- sthiti / adhikaar --
    def enable_demo(self, authority_role: str = "",
                    approval_ref: str = "") -> dict:
        """Demo/testnet chalu karo — adhikaar se hi.

        Asal network transport par OWNER/ADMIN/DEVELOPER role +
        approval ref lazmi hai. Mock/paper transport par spasht
        enable call hi adhikaar-kadam hai (asal paisa/network nahi),
        lekin galat role diya jaye to woh bhi BLOCK hoga.
        Live isse kabhi chalu nahi hota."""
        role = str(authority_role or "").strip().upper()
        if role and role not in DEMO_AUTHORITY_ROLES:
            self.enabled = False
            return {"status": "BLOCK", "broker": self.broker,
                    "reason": "role '%s' ko demo chalu karne ka adhikaar "
                              "nahi hai" % role, "network_call": False}
        if self._real_transport and self.real_transport_order_possible \
                and (not role
                                     or not str(approval_ref or "").strip()):
            self.enabled = False
            return {"status": "BLOCK", "broker": self.broker,
                    "reason": "asal transport par demo chalu karne ke liye "
                              "adhikaar role + approval ref lazmi hai",
                    "network_call": False}
        self.enabled = True
        self._authority = {"role": role or "EXPLICIT_MOCK_ENABLE",
                           "approval_ref": str(approval_ref or "")}
        return {"status": "ENABLED_DEMO", "broker": self.broker,
                "mode": self.mode, "network_call": False}

    def disable(self) -> None:
        self.enabled = False

    @property
    def host(self) -> str:
        return self.demo_host  # live host kabhi return nahi hota

    def _disabled_result(self, reason: str) -> dict:
        return {"status": "DISABLED", "broker": self.broker,
                "mode": self.mode, "reason": reason, "network_call": False,
                "accepted": False, "filled": False, "protected": False,
                "order_state": "NOT_SENT"}

    def _guard(self) -> Optional[dict]:
        """Order se pehle ki jaanch. Rukawat ho to result dict, warna None."""
        if not self.enabled:
            return self._disabled_result(
                "adapter default DISABLED hai; enable_demo() adhikaar "
                "se spasht roop se chahiye")
        if self.mode not in self.demo_modes or self.LIVE_ENABLED:
            return self._disabled_result("mode '%s' allowed nahi" % self.mode)
        if self._permission_blocked:
            return self._disabled_result(
                "key par withdrawal permission ON mili thi; key reject, "
                "order band")
        return None

    def _intent_guard(self, intent, require_stop_loss: bool = True) \
            -> Optional[dict]:
        """Seedha adapter call bhi pipeline ke buniyadi niyam nahi
        todega: sahi broker/mode, valid number, stop-loss lazmi."""
        blocked = self._guard()
        if blocked:
            return blocked
        reasons = []
        if str(getattr(intent, "mode", "")).lower() == "live":
            reasons.append("live intent adapter par DISABLED hai")
        elif str(getattr(intent, "mode", "")).lower() not in self.demo_modes:
            reasons.append("intent mode adapter mode se mel nahi khata")
        if str(getattr(intent, "broker", "")).lower() != self.broker:
            reasons.append("intent broker adapter se mel nahi khata")
        validate = getattr(intent, "validate", None)
        if callable(validate):
            decision = validate()
            if not decision.allowed:
                reasons.extend(decision.reasons)
        if require_stop_loss and getattr(intent, "stop_loss_price", None) is None:
            reasons.append("stop-loss bina order BLOCK")
        if reasons:
            result = self._disabled_result("; ".join(reasons))
            result["status"] = "BLOCK"
            return result
        return None

    def verify_key_permissions(self, permissions: dict) -> dict:
        """Withdrawal OFF ka saboot record karo. ON mile to key reject
        aur adapter band; saboot hi na mile to verified nahi mana
        jayega (asal transport par order phir bhi band rahega)."""
        from ..core import check_withdrawal_disabled
        decision = check_withdrawal_disabled(permissions or {})
        if decision.status == "BLOCK":
            self._permission_blocked = True
            self._permission_verified = False
            self.enabled = False
        elif decision.allowed:
            self._permission_blocked = False
            self._permission_verified = True
        else:
            self._permission_verified = False
        return {"status": decision.status, "reasons": decision.reasons,
                "permission_verified": self._permission_verified,
                "network_call": False}

    def _permission_guard(self) -> Optional[dict]:
        """Asal transport par withdrawal-OFF saboot bina order nahi.
        Mock par saboot na ho to order chalega lekin result mein
        permission_verified=False saaf dikhega."""
        if self._real_transport and not self._permission_verified:
            return self._disabled_result(
                "withdrawal OFF ka saboot record nahi hai; asal "
                "transport par order band")
        return None

    @staticmethod
    def _env(name: str) -> str:
        return os.environ.get(name, "").strip()

    # -- transport raasta (sab adapter yahi istemal karenge) --
    def _request(self, method: str, url: str, headers: dict,
                 body: Optional[dict] = None,
                 secrets: Iterable[str] = ()) -> dict:
        """Ek surakshit request. Jawab hamesha dict: http_status,
        body (sanitized), headers (sanitized), error_code.
        Timeout/galat JSON/unknown = error_code, success kabhi nahi.
        Raw exception/secret result mein kabhi nahi aata."""
        try:
            raw_result = self.transport(method, url, headers, body)
            resp = normalize_transport_result(raw_result)
        except TransportError as exc:
            return {"http_status": None, "body": {}, "headers": {},
                    "error_code": exc.code, "network_call": True}
        except TimeoutError:
            return {"http_status": None, "body": {}, "headers": {},
                    "error_code": "timeout", "network_call": True}
        except Exception:
            # Mock/transport ki raw galti mein secret/URL ho sakta hai.
            return {"http_status": None, "body": {}, "headers": {},
                    "error_code": "transport_error", "network_call": True}
        return {"http_status": resp.status,
                "body": sanitize(resp.body, secrets),
                "headers": sanitize(resp.headers, secrets),
                "_raw_headers": resp.headers,
                "_raw_body": resp.body,
                "error_code": resp.body.get("error_code")
                if isinstance(resp.body, dict) else None,
                "network_call": True}

    def request_raw(self, method: str, url: str, headers: dict,
                    raw_body: Optional[bytes] = None,
                    secrets: Iterable[str] = ()) -> dict:
        """Signed/raw request khaaka (Binance signed query/form jaisa).

        Mock transport ke paas `request_raw` ho to wahi chalega;
        warna purane callable ko raw body '_raw' ke roop mein milega
        taaki test bina asal network ke signature jaanch sake.
        Asal transport par urllib raw raasta chalega."""
        blocked = self._guard()
        if blocked:
            return {**blocked, "http_status": None, "body": {},
                    "headers": {}, "error_code": "disabled"}
        raw_fn = getattr(self.transport, "request_raw", None)
        try:
            if callable(raw_fn):
                resp = normalize_transport_result(
                    raw_fn(method, url, headers, raw_body))
            elif self._real_transport:
                resp = urllib_request_raw(method, url, headers, raw_body)
            else:
                body = None
                if raw_body:
                    body = {"_raw": raw_body.decode("utf-8", "replace")}
                resp = normalize_transport_result(
                    self.transport(method, url, headers, body))
        except TransportError as exc:
            return {"http_status": None, "body": {}, "headers": {},
                    "error_code": exc.code, "network_call": True}
        except TimeoutError:
            return {"http_status": None, "body": {}, "headers": {},
                    "error_code": "timeout", "network_call": True}
        except Exception:
            return {"http_status": None, "body": {}, "headers": {},
                    "error_code": "transport_error", "network_call": True}
        return {"http_status": resp.status,
                "body": sanitize(resp.body, secrets),
                "headers": sanitize(resp.headers, secrets),
                "_raw_headers": resp.headers, "_raw_body": resp.body,
                "error_code": resp.body.get("error_code")
                if isinstance(resp.body, dict) else None,
                "network_call": True}

    def _order_result(self, sent_status: str, response: dict,
                      accepted: bool = False, filled: bool = False,
                      protected: bool = False,
                      broker_order_id: str = "",
                      extra: Optional[dict] = None) -> dict:
        """Teen sthiti alag-alag. HTTP safal lekin broker saboot na
        mile to UNKNOWN + reconciliation; SENT tabhi jab accepted
        saboot ho. Fill/protection apne saboot bina kabhi True nahi."""
        http_status = response.get("http_status")
        error_code = response.get("error_code")
        if error_code or http_status is None:
            status, state = "UNKNOWN", "UNKNOWN"
            accepted = filled = protected = False
        elif http_status >= 300:
            status, state = "ERROR", "REJECTED"
            accepted = filled = protected = False
        elif not accepted:
            status, state = "UNKNOWN", "UNKNOWN"
            filled = protected = False
        else:
            status = sent_status
            state = ("PROTECTED" if protected else
                     "FILLED" if filled else "ACCEPTED")
            if not filled:
                protected = False
        result = {
            "status": status, "broker": self.broker, "mode": self.mode,
            "http_status": http_status,
            "response": response.get("body", {}),
            "network_call": True,
            "accepted": bool(accepted), "filled": bool(filled),
            "protected": bool(protected),
            "fill_verified": bool(filled),
            "protection_verified": bool(protected),
            "order_state": state,
            "broker_order_id": str(broker_order_id or ""),
            "permission_verified": self._permission_verified,
            "requires_reconciliation": state == "UNKNOWN",
        }
        if error_code:
            result["error_code"] = error_code
        if extra:
            result.update(extra)
        return result

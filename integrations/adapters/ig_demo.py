"""
IG REST — DEMO adapter. LIVE BAND / TAALA.

Official docs: https://labs.ig.com/rest-trading-api-guide
  Demo host : https://demo-api.ig.com/gateway/deal
  Live host : https://api.ig.com/gateway/deal     (code mein band)
  Session   : POST /session  {identifier, password}
              headers: X-IG-API-KEY, Version: 2
              jawab headers mein CST + X-SECURITY-TOKEN milte hain
  Order     : POST /positions/otc  (Version: 2)
              headers: X-IG-API-KEY, CST, X-SECURITY-TOKEN

Design niyam:
  * API key customer khud My Account se banata hai; demo/live key alag.
  * Password sirf session banane ke pal istemal hota hai — object par
    store NAHI hota, log mein NAHI jata. Sirf session tokens (CST /
    X-SECURITY-TOKEN) memory mein rehte hain, session khatm = tokens khatm.
  * Credentials env se: IG_DEMO_API_KEY, IG_DEMO_CST, IG_DEMO_SECURITY_TOKEN
    (ya create_session se mile tokens). Na hon to network call nahi.
"""

from __future__ import annotations

from typing import Optional

from ..core import OrderIntent
from .base import AdapterBase, Transport


class IgDemoAdapter(AdapterBase):
    broker = "ig"
    demo_host = "https://demo-api.ig.com/gateway/deal"
    live_host = "https://api.ig.com/gateway/deal"  # pehchan matra, band hai
    demo_modes = ("demo", "paper")

    def __init__(self, mode: str = "demo",
                 transport: Optional[Transport] = None) -> None:
        super().__init__(mode=mode, transport=transport)
        self._cst = ""
        self._security_token = ""

    # -- session design --
    @staticmethod
    def build_session_payload(identifier: str, password: str) -> dict:
        """Session payload. Password yahin rehta hai, kahin store nahi."""
        return {"identifier": identifier, "password": password}

    def create_session(self, identifier: str, password: str) -> dict:
        """Demo session banao. Password argument ke bahar kahin nahi jata;
        sirf CST / X-SECURITY-TOKEN memory mein rakhe jate hain.
        Tokens headers contract se aate hain; token na mile to
        SESSION_DEMO daava kabhi nahi hoga."""
        blocked = self._guard()
        if blocked:
            return blocked
        api_key = self._env("IG_DEMO_API_KEY")
        if not api_key or not identifier or not password:
            return self._disabled_result(
                "IG demo API key/identifier/password maujood nahi; "
                "network call nahi hui")
        headers = {"X-IG-API-KEY": api_key, "Version": "2"}
        payload = self.build_session_payload(identifier, password)
        response = self._request("POST", self.host + "/session",
                                 headers, payload,
                                 secrets=(api_key, password))
        resp_headers = response.get("_raw_headers") or {}
        # Header naam case-insensitive hote hain.
        lowered = {str(k).lower(): v for k, v in resp_headers.items()}
        cst = lowered.get("cst", "")
        token = lowered.get("x-security-token", "")
        http_status = response.get("http_status")
        if http_status is not None and http_status < 300 and cst and token:
            self._cst, self._security_token = cst, token
            status = "SESSION_DEMO"
        else:
            self._cst = self._security_token = ""
            status = "ERROR" if http_status and http_status >= 300 else "UNKNOWN"
        result = {"status": status, "broker": self.broker,
                  "mode": self.mode, "http_status": http_status,
                  "network_call": True,
                  "session_tokens_received": bool(self._cst
                                                  and self._security_token),
                  "requires_reconciliation": status == "UNKNOWN"}
        if response.get("error_code"):
            result["error_code"] = response["error_code"]
        return result

    # -- payload (shudh function, bina network test hota hai) --
    @staticmethod
    def build_order_payload(intent: OrderIntent, currency: str = "USD") -> dict:
        """IG OTC position. UP -> BUY, DOWN -> SELL (IG API ke shabd).
        Instrument = IG epic, e.g. CS.D.EURUSD.MINI.IP"""
        payload = {
            "epic": intent.instrument,
            "expiry": "-",
            "direction": "BUY" if intent.direction == "UP" else "SELL",
            "size": intent.quantity,
            "orderType": "MARKET",
            "guaranteedStop": False,
            "forceOpen": False,  # risk bypass kabhi nahi
            "currencyCode": currency,
        }
        if intent.stop_loss_price is not None:
            payload["stopLevel"] = intent.stop_loss_price
        if intent.objective_price is not None:
            payload["limitLevel"] = intent.objective_price
        return payload

    def place_order(self, intent: OrderIntent) -> dict:
        blocked = self._intent_guard(intent)
        if blocked:
            return blocked
        api_key = self._env("IG_DEMO_API_KEY")
        cst = self._cst or self._env("IG_DEMO_CST")
        token = self._security_token or self._env("IG_DEMO_SECURITY_TOKEN")
        if not (api_key and cst and token):
            return self._disabled_result(
                "IG demo API key/session env mein nahi hai; "
                "network call nahi hui (koi key maangi nahi gayi)")
        headers = {"X-IG-API-KEY": api_key, "CST": cst,
                   "X-SECURITY-TOKEN": token, "Version": "2"}
        payload = self.build_order_payload(intent)
        response = self._request("POST", self.host + "/positions/otc",
                                 headers, payload,
                                 secrets=(api_key, cst, token))
        body = response.get("_raw_body") or {}
        # IG order jawab mein dealReference aata hai; woh sirf
        # acceptance hai. Fill/protection ke liye deal confirmation
        # (dealStatus ACCEPTED + dealId + stop/limit level) lazmi hai.
        deal_ref = str(body.get("dealReference") or "")
        deal_id = str(body.get("dealId") or "")
        deal_status = str(body.get("dealStatus") or "").upper()
        accepted = bool(deal_ref or deal_id) and deal_status != "REJECTED"
        filled = bool(deal_id and deal_status == "ACCEPTED")
        protected = bool(filled and body.get("stopLevel") is not None
                         and body.get("limitLevel") is not None)
        return self._order_result(
            "SENT_DEMO", response, accepted=accepted, filled=filled,
            protected=protected, broker_order_id=deal_id or deal_ref,
            extra={"deal_reference": deal_ref,
                   "protection_required": not protected,
                   "confirmation_required": accepted and not filled})

    def __repr__(self) -> str:  # session token kabhi print nahi hoga
        return "IgDemoAdapter(mode=%s, enabled=%s, session=***REDACTED***)" % (
            self.mode, self.enabled)

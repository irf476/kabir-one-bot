"""
CoinDCX — FIU-compliant India crypto exchange adapter. LIVE BAND.

Chunaav wajah (12 Dec 2026 jaanch): CoinDCX ka FIU-registered entity
Neblio Technologies Pvt Ltd uski apni site par likha hai; API docs
https://docs.coindcx.com par hain, API par abhi fees nahi likhi hai;
API se Limit/Market order, Funds Balance, Account Details milte hain.
Withdrawal endpoint trading API mein hai hi nahi, phir bhi key par
withdrawal OFF jaanch anivarya rakhi hai.

Official API aakaar:
  Host   : https://api.coindcx.com
  Create : POST /exchange/v1/orders/create
  Cancel : POST /exchange/v1/orders/cancel
  Active : POST /exchange/v1/orders/active_orders
  Balance: POST /exchange/v1/users/balances
  Auth   : header X-AUTH-APIKEY + X-AUTH-SIGNATURE
           (HMAC-SHA256, secret se, exact JSON body par)

TAALA: CoinDCX ka public sandbox docs mein nahi mila. Isliye Dhan ki
tarah ye adapter bhi asal network par order nahi bhej sakta:
  * mode sirf paper/demo; live LiveLockedError.
  * Mock transport inject kiye bina network call band.
  * Credentials env se: COINDCX_API_KEY, COINDCX_API_SECRET.
  * Sirf INR spot market (BTCINR aadi); leverage/futures is adapter
    mein hai hi nahi.
"""

from __future__ import annotations

import hashlib
import hmac
import json
import time
from typing import Optional

from ..core import OrderIntent, check_withdrawal_disabled
from .base import AdapterBase, Transport


class CoinDCXIndiaAdapter(AdapterBase):
    broker = "coindcx"
    demo_host = "https://api.coindcx.com"  # asal host; mock bina band
    live_host = "https://api.coindcx.com"  # pehchan matra, band hai
    demo_modes = ("paper", "demo")
    real_transport_order_possible = False  # mock bina order band

    def __init__(self, mode: str = "paper",
                 transport: Optional[Transport] = None) -> None:
        self._mock_transport = transport is not None
        super().__init__(mode=mode, transport=transport)

    @staticmethod
    def sign(body_json: str, secret: str) -> str:
        return hmac.new(secret.encode(), body_json.encode(),
                        hashlib.sha256).hexdigest()

    @staticmethod
    def build_order_body(intent: OrderIntent,
                         timestamp_ms: Optional[int] = None,
                         limit_price: Optional[float] = None) -> dict:
        """Spot order. CoinDCX spot mein bracket/SL-Target ek order mein
        nahi hai — engine entry ke baad SL aur Target ke alag limit
        order lagayega, ek fill hote hi dusra cancel (OCO vyavhaar).
        Modify endpoint spot mein nahi hai — cancel + naya order."""
        market = (intent.instrument or "").upper()
        if not market.endswith("INR"):
            raise ValueError("sirf INR spot market chalega: %s" % market)
        body = {
            "side": "buy" if intent.direction == "UP" else "sell",
            "order_type": "limit_order" if limit_price else "market_order",
            "market": market,
            "total_quantity": float(intent.quantity),
            "timestamp": timestamp_ms if timestamp_ms is not None
                         else int(time.time() * 1000),
        }
        if limit_price:
            body["price_per_unit"] = float(limit_price)
        return body

    @staticmethod
    def verify_permissions(permissions: dict) -> dict:
        decision = check_withdrawal_disabled(permissions)
        return {"status": decision.status, "reasons": decision.reasons}

    def set_permissions(self, permissions: dict) -> dict:
        """Withdrawal OFF saboot record; ON ho to adapter band."""
        return self.verify_key_permissions(permissions)

    def _india_guard(self, intent: OrderIntent) -> Optional[dict]:
        blocked = self._intent_guard(intent)
        if blocked:
            return blocked
        if intent.country and intent.country.upper() != "IN":
            return self._disabled_result(
                "CoinDCX adapter India customer ke liye hai")
        if not self._mock_transport:
            return self._disabled_result(
                "CoinDCX sandbox nahi mila; asal network order approval "
                "tak code mein band hai, sirf mock test chalega")
        return None

    def _call(self, path: str, body: dict) -> dict:
        api_key = self._env("COINDCX_API_KEY")
        secret = self._env("COINDCX_API_SECRET")
        if not api_key or not secret:
            return self._disabled_result(
                "CoinDCX key/secret env mein nahi; network call nahi hui")
        raw = json.dumps(body, separators=(",", ":"))
        headers = {"X-AUTH-APIKEY": api_key,
                   "X-AUTH-SIGNATURE": self.sign(raw, secret),
                   "Content-Type": "application/json"}
        response = self._request("POST", self.host + path, headers, body,
                                 secrets=(api_key, secret,
                                          headers["X-AUTH-SIGNATURE"]))
        raw = response.get("_raw_body") or {}
        order_id = str(raw.get("orderId") or raw.get("id") or "")
        order_status = str(raw.get("orderStatus") or raw.get("status")
                           or "").upper()
        accepted = bool(order_id) and order_status not in (
            "REJECTED", "CANCELLED", "CANCELED", "EXPIRED")
        filled = accepted and order_status in ("FILLED", "COMPLETE",
                                               "COMPLETED")
        result = self._order_result(
            "SENT_MOCK", response, accepted=accepted, filled=filled,
            protected=False, broker_order_id=order_id,
            extra={"mock": True, "protection_required": True})
        if response.get("http_status") is not None \
                and response["http_status"] < 300 \
                and not response.get("error_code") and not order_id:
            # Balance/active jaisi read call: jawab mila, lekin
            # order accepted/filled ka daava bilkul nahi.
            result["status"] = "SENT_MOCK"
            result["order_state"] = "READ_OK"
            result["requires_reconciliation"] = False
        return result

    def place_order(self, intent: OrderIntent) -> dict:
        blocked = self._india_guard(intent)
        if blocked:
            return blocked
        try:
            body = self.build_order_body(intent)
        except ValueError as exc:
            return self._disabled_result(str(exc))
        return self._call("/exchange/v1/orders/create", body)

    def cancel_order(self, order_id: str) -> dict:
        if not self.enabled or not self._mock_transport:
            return self._disabled_result(
                "cancel band hai: adapter disabled ya mock transport nahi")
        return self._call("/exchange/v1/orders/cancel",
                          {"id": order_id,
                           "timestamp": int(time.time() * 1000)})

    def balances(self) -> dict:
        if not self.enabled or not self._mock_transport:
            return self._disabled_result(
                "balances band hai: adapter disabled ya mock transport nahi")
        return self._call("/exchange/v1/users/balances",
                          {"timestamp": int(time.time() * 1000)})

    def order_status(self, order_id: str) -> dict:
        """POST /exchange/v1/orders/status — asal order status."""
        if not self.enabled or not self._mock_transport:
            return self._disabled_result("order_status band hai")
        return self._call("/exchange/v1/orders/status",
                          {"id": order_id,
                           "timestamp": int(time.time() * 1000)})

    def active_orders(self, market: str = "BTCINR") -> dict:
        if not self.enabled or not self._mock_transport:
            return self._disabled_result("active_orders band hai")
        return self._call("/exchange/v1/orders/active_orders",
                          {"market": market,
                           "timestamp": int(time.time() * 1000)})

    def place_limit_order(self, intent: OrderIntent,
                          limit_price: float) -> dict:
        """SL/Target leg ke liye limit order (spot bracket nahi hai)."""
        blocked = self._india_guard(intent)
        if blocked:
            return blocked
        body = self.build_order_body(intent, limit_price=limit_price)
        return self._call("/exchange/v1/orders/create", body)


    def __repr__(self) -> str:
        return "CoinDCXIndiaAdapter(mode=%s, enabled=%s, key=***REDACTED***)" % (
            self.mode, self.enabled)

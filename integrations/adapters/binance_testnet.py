"""
Binance Spot — TESTNET adapter. LIVE BAND / TAALA.

Official docs: https://github.com/binance/binance-spot-api-docs
  Testnet host : https://testnet.binance.vision
  Live host    : https://api.binance.com            (code mein band)
  Order        : POST /api/v3/order  (signed)
  Auth         : header X-MBX-APIKEY + query string par HMAC-SHA256
                 signature (secret se), timestamp + recvWindow

Suraksha niyam:
  * API key par trade ON, withdrawal hamesha OFF. Permission jaanch
    `verify_permissions()` se: enableWithdrawals True mile to key reject.
    (Asal restrictions jaanch live account par GET
    /sapi/v1/account/apiRestrictions se hoti hai; testnet par woh
    endpoint nahi hai, isliye yahan permission dict ki jaanch design hai —
    live se pehle asal endpoint jaanch anivarya hogi.)
  * Secret sirf env se: BINANCE_TESTNET_API_KEY, BINANCE_TESTNET_API_SECRET.
    Na hon to network call nahi hoti. Secret log/repr mein kabhi nahi.
"""

from __future__ import annotations

import hashlib
import hmac
import time
from typing import Optional
from urllib.parse import urlencode

from ..core import OrderIntent, check_withdrawal_disabled
from .base import AdapterBase, Transport


class BinanceTestnetAdapter(AdapterBase):
    broker = "binance"
    demo_host = "https://testnet.binance.vision"
    live_host = "https://api.binance.com"  # pehchan matra, band hai
    demo_modes = ("testnet", "demo", "paper")

    def __init__(self, mode: str = "testnet",
                 transport: Optional[Transport] = None) -> None:
        super().__init__(mode=mode, transport=transport)

    # -- signing (shudh function, fixed vector se test hota hai) --
    @staticmethod
    def sign(query_string: str, secret: str) -> str:
        """Binance niyam: HMAC-SHA256(secret, queryString) hex."""
        return hmac.new(secret.encode(), query_string.encode(),
                        hashlib.sha256).hexdigest()

    @staticmethod
    def build_order_params(intent: OrderIntent,
                           timestamp_ms: Optional[int] = None) -> dict:
        """Spot market order params. UP -> BUY, DOWN -> SELL (API shabd).
        Note: spot par DOWN ka matlab maujooda holding bechna hai;
        short/margin is adapter mein hai hi nahi."""
        return {
            "symbol": intent.instrument,          # e.g. BTCUSDT
            "side": "BUY" if intent.direction == "UP" else "SELL",
            "type": "MARKET",
            "quantity": ("%.8f" % intent.quantity).rstrip("0").rstrip("."),
            "timestamp": timestamp_ms if timestamp_ms is not None
                         else int(time.time() * 1000),
            "recvWindow": 5000,
        }

    def build_signed_query(self, intent: OrderIntent, secret: str,
                           timestamp_ms: Optional[int] = None) -> str:
        params = self.build_order_params(intent, timestamp_ms)
        qs = urlencode(params)
        return qs + "&signature=" + self.sign(qs, secret)

    @staticmethod
    def verify_permissions(restrictions: dict) -> dict:
        """Withdrawal band jaanch. ON mile to key reject (BLOCK);
        saboot na mile to WAIT — verified kabhi nahi."""
        decision = check_withdrawal_disabled(restrictions)
        return {"status": decision.status, "reasons": decision.reasons}

    def set_permissions(self, restrictions: dict) -> dict:
        """Permission saboot is adapter par record karo. Withdrawal
        ON ho to adapter turant band ho jayega."""
        return self.verify_key_permissions(restrictions)

    def place_order(self, intent: OrderIntent) -> dict:
        blocked = self._intent_guard(intent)
        if blocked:
            return blocked
        blocked = self._permission_guard()
        if blocked:
            return blocked
        api_key = self._env("BINANCE_TESTNET_API_KEY")
        secret = self._env("BINANCE_TESTNET_API_SECRET")
        if not api_key or not secret:
            return self._disabled_result(
                "Binance testnet key/secret env mein nahi hai; "
                "network call nahi hui (koi key maangi nahi gayi)")
        signed_qs = self.build_signed_query(intent, secret)
        url = "%s/api/v3/order?%s" % (self.host, signed_qs)
        headers = {"X-MBX-APIKEY": api_key,
                   "Content-Type": "application/x-www-form-urlencoded"}
        # Signed request raw raaste se jayegi; signature/secret
        # result ya error mein kabhi nahi aayega.
        response = self.request_raw("POST", url, headers, b"",
                                    secrets=(api_key, secret))
        body = response.get("_raw_body") or {}
        order_id = str(body.get("orderId") or "")
        order_status = str(body.get("status") or "").upper()
        try:
            executed = float(body.get("executedQty") or 0)
        except (TypeError, ValueError):
            executed = 0.0
        accepted = bool(order_id) and order_status in (
            "NEW", "PARTIALLY_FILLED", "FILLED")
        filled = bool(accepted and order_status == "FILLED"
                      and executed > 0)
        # Spot MARKET order ke saath SL/objective leg attach nahi
        # hoti — protection ka daava yahan kabhi nahi; alag
        # protective order verify hone par hi protected mana jayega.
        return self._order_result(
            "SENT_TESTNET", response, accepted=accepted, filled=filled,
            protected=False, broker_order_id=order_id,
            extra={"partially_filled": order_status == "PARTIALLY_FILLED",
                   "protection_required": True})

    def __repr__(self) -> str:
        return "BinanceTestnetAdapter(mode=%s, enabled=%s, key=***REDACTED***)" % (
            self.mode, self.enabled)

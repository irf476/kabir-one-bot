"""
Dhan (DhanHQ API v2) — India legal markets adapter. LIVE BAND / TAALA.

Chunaav wajah (12 Dec 2026 jaanch):
  * Trading APIs muft hain; Data APIs alag paid plan hai (kharcha
    manzoori bina nahi lagega).
  * Instrument master mein MCX Commodity (MCX_COMM) aur Currency
    segment spasht hai; order/modify/cancel, positions, holdings,
    Super Order (entry + target + stop-loss ek request mein) uplabdh.
  * Upstox par MCX API order asthayi roop se band report hua, isliye
    pehla broker Dhan rakha. Zerodha/Fyers dusra vikalp rahenge.

Official docs: https://docs.dhanhq.co/api/v2/orders
  Base        : https://api.dhan.co/v2   (live host — code mein band)
  Place       : POST   /orders
  Modify      : PUT    /orders/{order-id}
  Cancel      : DELETE /orders/{order-id}
  Super Order : POST   /super/orders  (targetPrice + stopLossPrice)
  Positions   : GET    /positions
  Holdings    : GET    /holdings
  Auth        : header access-token + client-id; order placement/
                modification/cancellation par Static IP whitelisting
                anivarya hai (SEBI retail algo framework).

TAALA: Dhan ka koi alag demo/sandbox host nahi hai. Isliye ye adapter
asal network par order BHEJ HI NAHI SAKTA jab tak likhit approval ke
baad alag badlaav na ho:
  * mode sirf paper/demo; live mode LiveLockedError.
  * Transport inject kiye bina (mock/sandbox) network call band —
    default urllib transport par order hamesha DISABLED rahega.
  * Credentials env se hi: DHAN_CLIENT_ID, DHAN_ACCESS_TOKEN.
    Na hon to network call nahi. Secret log/repr mein kabhi nahi.
  * Offshore XAUUSD/CFD symbol BLOCK; sirf india_instruments suchi.
"""

from __future__ import annotations

from typing import Optional

from ..core import OrderIntent
from .base import AdapterBase, Transport
from .india_instruments import is_offshore_blocked, lookup


class DhanIndiaAdapter(AdapterBase):
    broker = "dhan"
    demo_host = "https://api.dhan.co/v2"   # asal host; mock bina band
    live_host = "https://api.dhan.co/v2"   # pehchan matra, band hai
    demo_modes = ("paper", "demo")
    real_transport_order_possible = False  # mock bina order band

    def __init__(self, mode: str = "paper",
                 transport: Optional[Transport] = None) -> None:
        self._mock_transport = transport is not None
        super().__init__(mode=mode, transport=transport)

    # -- payload (shudh function, test hota hai) --
    @staticmethod
    def build_super_order_payload(intent: OrderIntent, security_id: str,
                                  entry_price: float,
                                  dhan_client_id: str = "") -> dict:
        """Super Order: entry + Target (7% objective price) + SL (4% risk
        price) ek request mein. SL/Target intent se aate hain; bina SL
        payload banta hi nahi."""
        if intent.stop_loss_price is None or intent.objective_price is None:
            raise ValueError("Super Order ke liye SL aur Target dono anivarya")
        info = lookup(intent.instrument)
        if info is None:
            raise ValueError("instrument India suchi mein nahi: %s"
                             % intent.instrument)
        return {
            "dhanClientId": dhan_client_id,
            "correlationId": "kabir-%s-%s" % (intent.customer_id,
                                              intent.instrument),
            "transactionType": "BUY" if intent.direction == "UP" else "SELL",
            "exchangeSegment": info["segment"],
            "productType": "INTRADAY",
            "orderType": "LIMIT",
            "validity": "DAY",
            "securityId": str(security_id),
            "quantity": int(intent.quantity),
            "price": float(entry_price),
            "targetPrice": float(intent.objective_price),
            "stopLossPrice": float(intent.stop_loss_price),
            "trailingJump": 0,
        }

    @staticmethod
    def build_modify_payload(order_type: str = "LIMIT", quantity: int = 0,
                             price: float = 0.0, trigger_price: float = 0.0,
                             validity: str = "DAY",
                             leg_name: str = "ENTRY_LEG") -> dict:
        return {"orderType": order_type, "legName": leg_name,
                "quantity": int(quantity), "price": float(price),
                "triggerPrice": float(trigger_price),
                "disclosedQuantity": 0, "validity": validity}

    # -- suraksha jaanch --
    def _india_guard(self, intent: OrderIntent) -> Optional[dict]:
        blocked = self._intent_guard(intent)
        if blocked:
            return blocked
        if is_offshore_blocked(intent.instrument):
            return self._disabled_result(
                "offshore %s India mein band hai; sirf NSE/BSE currency "
                "aur MCX chalega" % intent.instrument)
        if lookup(intent.instrument) is None:
            return self._disabled_result(
                "instrument %s India suchi mein nahi" % intent.instrument)
        if intent.country and intent.country.upper() != "IN":
            return self._disabled_result(
                "Dhan adapter sirf India customer ke liye hai")
        if not self._mock_transport:
            return self._disabled_result(
                "Dhan ka demo host nahi hai; asal network order approval "
                "tak code mein band hai, sirf mock/sandbox test chalega")
        return None

    def _headers(self) -> Optional[dict]:
        client_id = self._env("DHAN_CLIENT_ID")
        token = self._env("DHAN_ACCESS_TOKEN")
        if not client_id or not token:
            return None
        return {"access-token": token, "client-id": client_id,
                "Content-Type": "application/json",
                "Accept": "application/json"}

    def _call(self, method: str, path: str,
              body: Optional[dict] = None) -> dict:
        headers = self._headers()
        if headers is None:
            return self._disabled_result(
                "Dhan client-id/access-token env mein nahi; network call "
                "nahi hui (koi secret maanga nahi gaya)")
        response = self._request(method, self.host + path, headers, body,
                                 secrets=(headers.get("access-token", ""),))
        raw = response.get("_raw_body") or {}
        order_id = str(raw.get("orderId") or raw.get("order_id") or "")
        order_status = str(raw.get("orderStatus") or raw.get("status")
                           or "").upper()
        accepted = bool(order_id) and order_status not in (
            "REJECTED", "CANCELLED", "CANCELED", "EXPIRED")
        filled = accepted and order_status in ("TRADED", "FILLED",
                                               "COMPLETE", "COMPLETED")
        # Super Order leg ka alag saboot mile bina protection daava nahi.
        protected = bool(filled and raw.get("stopLossLegStatus")
                         and raw.get("targetLegStatus"))
        result = self._order_result(
            "SENT_MOCK", response, accepted=accepted, filled=filled,
            protected=protected, broker_order_id=order_id,
            extra={"mock": True})
        # Read/status call par order saboot na ho to bhi mock jawab
        # SENT_MOCK rahega, lekin accepted/filled False saaf rahenge.
        if method == "GET" and response.get("http_status") is not None \
                and response["http_status"] < 300 \
                and not response.get("error_code"):
            result["status"] = "SENT_MOCK"
            result["order_state"] = "ACCEPTED" if accepted else "READ_OK"
            result["requires_reconciliation"] = False
        return result

    # -- order lifecycle --
    def place_order(self, intent: OrderIntent, security_id: str = "",
                    entry_price: float = 0.0) -> dict:
        blocked = self._india_guard(intent)
        if blocked:
            return blocked
        if not security_id:
            return self._disabled_result(
                "securityId scrip master se resolve nahi hui; order band")
        if entry_price <= 0:
            return self._disabled_result("entry_price chahiye Super Order ke liye")
        payload = self.build_super_order_payload(
            intent, security_id, entry_price,
            dhan_client_id=self._env("DHAN_CLIENT_ID"))
        return self._call("POST", "/super/orders", payload)

    def modify_order(self, order_id: str, **kw) -> dict:
        if not self.enabled or not self._mock_transport:
            return self._disabled_result(
                "modify band hai: adapter disabled ya mock transport nahi")
        return self._call("PUT", "/orders/%s" % order_id,
                          self.build_modify_payload(**kw))

    def cancel_order(self, order_id: str) -> dict:
        if not self.enabled or not self._mock_transport:
            return self._disabled_result(
                "cancel band hai: adapter disabled ya mock transport nahi")
        return self._call("DELETE", "/orders/%s" % order_id)

    def positions(self) -> dict:
        if not self.enabled or not self._mock_transport:
            return self._disabled_result(
                "positions band hai: adapter disabled ya mock transport nahi")
        return self._call("GET", "/positions")

    def holdings(self) -> dict:
        if not self.enabled or not self._mock_transport:
            return self._disabled_result(
                "holdings band hai: adapter disabled ya mock transport nahi")
        return self._call("GET", "/holdings")

    # -- order status / super leg / account jaanch (mock transport par) --
    def order_status(self, order_id: str) -> dict:
        """GET /orders/{order-id} — asal order status yahi se milega."""
        if not self.enabled or not self._mock_transport:
            return self._disabled_result(
                "order_status band hai: adapter disabled ya mock transport nahi")
        return self._call("GET", "/orders/%s" % order_id)

    def order_book(self) -> dict:
        if not self.enabled or not self._mock_transport:
            return self._disabled_result("order_book band hai")
        return self._call("GET", "/orders")

    def modify_super_leg(self, order_id: str, leg_name: str = "STOP_LOSS_LEG",
                         quantity: int = 0, price: float = 0.0) -> dict:
        """PUT /super/orders/{order-id} — SL/Target leg badalna."""
        if not self.enabled or not self._mock_transport:
            return self._disabled_result("modify_super_leg band hai")
        body = {"legName": leg_name, "quantity": int(quantity),
                "price": float(price)}
        return self._call("PUT", "/super/orders/%s" % order_id, body)

    def cancel_super_leg(self, order_id: str,
                         leg_name: str = "ENTRY_LEG") -> dict:
        """DELETE /super/orders/{order-id}/{leg-name} — close/cancel."""
        if not self.enabled or not self._mock_transport:
            return self._disabled_result("cancel_super_leg band hai")
        return self._call("DELETE",
                          "/super/orders/%s/%s" % (order_id, leg_name))

    def fundlimit(self) -> dict:
        """GET /fundlimit — token jaanch ka read-only endpoint."""
        if not self.enabled or not self._mock_transport:
            return self._disabled_result("fundlimit band hai")
        return self._call("GET", "/fundlimit")


    def __repr__(self) -> str:
        return "DhanIndiaAdapter(mode=%s, enabled=%s, key=***REDACTED***)" % (
            self.mode, self.enabled)

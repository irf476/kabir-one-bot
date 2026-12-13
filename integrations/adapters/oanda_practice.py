"""
OANDA v20 REST — PRACTICE (demo) adapter. LIVE BAND / TAALA.

Official docs: https://developer.oanda.com/rest-live-v20/order-ep/
  Practice host : https://api-fxpractice.oanda.com
  Live host     : https://api-fxtrade.oanda.com   (code mein band)
  Order         : POST /v3/accounts/{accountID}/orders
  Auth          : Authorization: Bearer <personal access token>
                  (token customer khud OANDA Hub se banata hai;
                   practice aur live token alag hote hain)

Credentials sirf env se: OANDA_PRACTICE_TOKEN, OANDA_PRACTICE_ACCOUNT_ID.
Token na ho ya adapter Disabled ho to network call bilkul nahi hoti.
"""

from __future__ import annotations

from typing import Optional

from ..core import OrderIntent
from .base import AdapterBase, Transport


class OandaPracticeAdapter(AdapterBase):
    broker = "oanda"
    demo_host = "https://api-fxpractice.oanda.com"
    live_host = "https://api-fxtrade.oanda.com"  # pehchan matra, band hai
    demo_modes = ("demo", "paper")

    def __init__(self, mode: str = "demo",
                 transport: Optional[Transport] = None) -> None:
        super().__init__(mode=mode, transport=transport)

    # -- payload (shudh function, bina network test hota hai) --
    @staticmethod
    def build_order_payload(intent: OrderIntent) -> dict:
        """OANDA v20 market order. UP = positive units, DOWN = negative.
        Stop-loss / objective price order ke saath hi jate hain."""
        units = int(intent.quantity)
        if intent.direction == "DOWN":
            units = -abs(units)
        order = {
            "type": "MARKET",
            "instrument": intent.instrument,      # e.g. EUR_USD, XAU_USD
            "units": str(units),
            "timeInForce": "FOK",
            "positionFill": "DEFAULT",
        }
        if intent.stop_loss_price is not None:
            order["stopLossOnFill"] = {"price": "%.5f" % intent.stop_loss_price}
        if intent.objective_price is not None:
            order["takeProfitOnFill"] = {"price": "%.5f" % intent.objective_price}
        return {"order": order}

    def place_order(self, intent: OrderIntent) -> dict:
        blocked = self._intent_guard(intent)
        if blocked:
            return blocked
        token = self._env("OANDA_PRACTICE_TOKEN")
        account_id = self._env("OANDA_PRACTICE_ACCOUNT_ID")
        if not token or not account_id:
            return self._disabled_result(
                "OANDA practice token/account env mein nahi hai; "
                "network call nahi hui (koi key maangi nahi gayi)")
        url = "%s/v3/accounts/%s/orders" % (self.host, account_id)
        headers = {"Authorization": "Bearer " + token,
                   "Accept-Datetime-Format": "RFC3339"}
        payload = self.build_order_payload(intent)
        response = self._request("POST", url, headers, payload,
                                 secrets=(token, account_id))
        body = response.get("_raw_body") or {}
        fill = body.get("orderFillTransaction") or {}
        create = body.get("orderCreateTransaction") or {}
        cancel = body.get("orderCancelTransaction") or {}
        reject = body.get("orderRejectTransaction") or {}
        broker_id = str(fill.get("id") or create.get("id") or "")
        # Teen sthiti alag: create = accepted, fill transaction =
        # filled, protection tabhi jab fill ke saath SL/objective
        # leg ka spasht saboot mile. Cancel/reject = accepted nahi.
        accepted = bool(broker_id) and not cancel and not reject
        filled = bool(fill.get("id")) and accepted
        trade = fill.get("tradeOpened") or fill.get("tradeReduced") or {}
        protected = bool(filled and trade.get("tradeID") and (
            fill.get("stopLossOnFill") or fill.get("takeProfitOnFill")
            or body.get("stopLossTransaction")
            or body.get("takeProfitTransaction")))
        return self._order_result(
            "SENT_DEMO", response, accepted=accepted, filled=filled,
            protected=protected, broker_order_id=broker_id,
            extra={"protection_required": not protected})

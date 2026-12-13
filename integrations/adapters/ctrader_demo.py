"""
cTrader Open API — DEMO adapter khaaka. LIVE BAND / TAALA.

Official docs: https://help.ctrader.com/open-api/
  Demo host : demo.ctraderapi.com (Protobuf/WebSocket, port 5035)
  Live host : live.ctraderapi.com (code mein band)
  Auth      : Spotware app registration + review, phir customer cTrader
              ID se OAuth2 consent; access token account-wise.
  Broker    : IC Markets / Pepperstone / FP Markets cTrader account
              ek hi integration se jud sakte hain (Kenya IC Markets KE
              CMA licence 199 raasta report mein hai).

Sthiti: Spotware app review aur customer OAuth bina asal order nahi
ja sakta. Ye khaaka payload banata aur taale lagata hai; transport
demo token milne par Protobuf client se judega. Credential na ho to
network call bilkul nahi. Password kabhi store nahi, sirf OAuth token
KeyVault mein encrypted rahega, withdrawal ka sawaal hi nahi (trading
token se paisa nahi nikalta).
"""

from __future__ import annotations

from typing import Optional

from ..core import OrderIntent
from .base import AdapterBase, Transport


class CTraderDemoAdapter(AdapterBase):
    broker = "ctrader"
    demo_host = "demo.ctraderapi.com"
    live_host = "live.ctraderapi.com"   # pehchan matra, band hai
    demo_modes = ("demo", "paper")

    def __init__(self, mode: str = "demo",
                 transport: Optional[Transport] = None) -> None:
        super().__init__(mode=mode, transport=transport)

    @staticmethod
    def build_order_payload(intent: OrderIntent) -> dict:
        """ProtoOANewOrderReq ka khaaka (market order, SL/TP saath)."""
        return {
            "payloadType": "ProtoOANewOrderReq",
            "symbolName": intent.instrument,          # e.g. EURUSD, XAUUSD
            "tradeSide": "BUY" if intent.direction == "UP" else "SELL",
            "orderType": "MARKET",
            "volume": int(intent.quantity * 100),     # cTrader volume units
            "stopLoss": intent.stop_loss_price,
            "takeProfit": intent.objective_price,
            "comment": "KabirOneBot demo",
        }

    def place_order(self, intent: OrderIntent) -> dict:
        blocked = self._intent_guard(intent)
        if blocked:
            return blocked
        token = self._env("CTRADER_DEMO_ACCESS_TOKEN")
        account_id = self._env("CTRADER_DEMO_ACCOUNT_ID")
        if not token or not account_id:
            return self._disabled_result(
                "cTrader demo OAuth token/account env mein nahi hai; "
                "Spotware app review + customer OAuth ke baad hi order "
                "jayega. Network call nahi hui, koi key maangi nahi gayi.")
        # Asal Protobuf transport demo token milne par judega. Tab tak
        # payload banakar bhi order bheja nahi jata — nakli SENT nahi.
        return self._disabled_result(
            "cTrader Protobuf transport abhi joda nahi gaya; payload "
            "taiyaar hai lekin order bheja NAHI gaya (demo test token "
            "milne par hoga).")

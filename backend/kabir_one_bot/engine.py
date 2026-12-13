"""Live auto-trading engine core.

Flow: signal -> consent/auto/kill/country checks -> risk sizing ->
broker order (idempotent) -> position tracking -> tick par SL/TP
auto-exit. Disconnect par order UNKNOWN rehta hai, duplicate resend
kabhi nahi; reconnect par broker se status reconcile hota hai.

India customer ke liye engine shuru hi nahi hota (hard block).
Sandbox Kenya/PENDING desh mein chal sakta hai; live sirf LiveGate
pass hone par (aaj: kahin nahi).
"""
from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from typing import Optional

from .broker import (BrokerAdapter, BrokerError, DisconnectedError,
                     LiveGateRejected, OrderRequest, OrderResult,
                     OrderStatus, Side)
from .config import CountryRegistry, CountryStatus, RiskConfig
from .risk import RiskEngine


@dataclass
class Signal:
    symbol: str
    side: Side
    stop_loss: float
    take_profit: Optional[float] = None   # None = risk engine 4% target
    client_order_id: str = field(
        default_factory=lambda: f"kob-{uuid.uuid4().hex[:16]}")


@dataclass
class EngineEvent:
    ts: float
    kind: str
    detail: str


class TradingEngine:
    def __init__(self, *, customer_id: str, country: str,
                 adapter: BrokerAdapter,
                 risk_config: RiskConfig | None = None,
                 registry: CountryRegistry | None = None,
                 consent: bool = False):
        self.customer_id = customer_id
        self.country = (country or "").strip().upper()
        self.adapter = adapter
        self.registry = registry or CountryRegistry()
        if self.registry.status(self.country) is CountryStatus.BLOCKED:
            raise BrokerError(
                f"{self.country} BLOCKED hai — Bot registration/trading band")
        self.risk = RiskEngine(risk_config)
        self.consent = consent          # spasht auto-trading consent
        self.auto_on = False            # customer khud ON karega
        self.kill_switch = False
        self.events: list[EngineEvent] = []
        self._seen_client_ids: set[str] = set()
        self._pending_unknown: dict[str, str] = {}  # client_id -> broker_id

    # -- controls -----------------------------------------------------------
    def _log(self, kind: str, detail: str) -> None:
        self.events.append(EngineEvent(time.time(), kind, detail))

    def set_consent(self, granted: bool) -> None:
        self.consent = granted
        if not granted:
            self.auto_on = False
        self._log("CONSENT", "granted" if granted else "revoked")

    def set_auto(self, on: bool) -> None:
        if on and not self.consent:
            raise BrokerError("Consent bina Auto ON nahi hoga")
        if on and self.kill_switch:
            raise BrokerError("Kill switch ON hai — pehle use band karo")
        self.auto_on = on
        self._log("AUTO", "ON" if on else "OFF")

    def customer_stop(self) -> None:
        """Customer kabhi bhi rok sakta hai — turant, bina sawaal."""
        self.auto_on = False
        self._log("CUSTOMER_STOP", "Auto band, naye order nahi")

    def engage_kill_switch(self, close_positions: bool = True) -> list[str]:
        """Emergency: naye order band + khuli positions band karne ki
        koshish. Band hona broker confirm kare tabhi maana jayega."""
        self.kill_switch = True
        self.auto_on = False
        closed = []
        if close_positions:
            for pos in list(self.adapter.positions()):
                try:
                    res = self.adapter.close_position(pos.symbol,
                                                      "kill-switch")
                    if res.status is OrderStatus.CLOSED:
                        closed.append(pos.symbol)
                except BrokerError as exc:
                    self._log("KILL_CLOSE_FAIL", f"{pos.symbol}: {exc}")
        self._log("KILL_SWITCH", f"band positions: {closed}")
        return closed

    def release_kill_switch(self) -> None:
        self.kill_switch = False
        self._log("KILL_SWITCH", "released (auto abhi bhi OFF hai)")

    # -- trading ------------------------------------------------------------
    def process_signal(self, signal: Signal) -> OrderResult:
        def reject(msg: str) -> OrderResult:
            self._log("REJECT", msg)
            return OrderResult(signal.client_order_id, "",
                               OrderStatus.REJECTED, message=msg)

        if self.kill_switch:
            return reject("Kill switch ON hai")
        if not self.auto_on:
            return reject("Auto OFF hai")
        if not self.consent:
            return reject("Auto-trading consent nahi hai")
        if signal.client_order_id in self._seen_client_ids:
            return reject("Duplicate client_order_id — order dobara nahi")
        self._seen_client_ids.add(signal.client_order_id)

        try:
            quote = self.adapter.market_data(signal.symbol)
        except DisconnectedError:
            return OrderResult(signal.client_order_id, "",
                               OrderStatus.UNKNOWN,
                               message="Disconnect — order bheja hi nahi")
        entry = quote.ask if signal.side is Side.BUY else quote.bid
        open_exposure = sum(p.quantity * p.entry_price
                            for p in self.adapter.positions())
        sizing = self.risk.size_position(
            balance=self.adapter.account_balance(), entry=entry,
            side=signal.side, stop_loss=signal.stop_loss,
            open_exposure=open_exposure)
        if not sizing.allowed:
            return reject("; ".join(sizing.reasons))

        req = OrderRequest(
            client_order_id=signal.client_order_id, symbol=signal.symbol,
            side=signal.side, quantity=sizing.quantity,
            stop_loss=signal.stop_loss,
            take_profit=signal.take_profit or sizing.take_profit_price)
        try:
            result = self.adapter.place_order(req)
        except LiveGateRejected as exc:
            return reject(str(exc))
        except DisconnectedError:
            # Order gaya ya nahi — pata nahi. UNKNOWN rakho, resend mat
            # karo; reconnect par reconcile hoga.
            self._pending_unknown[signal.client_order_id] = ""
            self._log("UNKNOWN", signal.client_order_id)
            return OrderResult(signal.client_order_id, "",
                               OrderStatus.UNKNOWN,
                               message="Disconnect — sthiti UNKNOWN, "
                                       "duplicate resend band")
        if result.status is OrderStatus.FILLED:
            self.risk.trades_today += 1
        self._log("ORDER", f"{signal.symbol} {signal.side.value} "
                           f"qty={sizing.quantity:.6f} "
                           f"risk={sizing.risk_amount:.2f} "
                           f"status={result.status.value}")
        return result

    def on_tick(self, symbol: str, price: float) -> list[OrderResult]:
        """SL/TP auto-exit jaanch har tick par."""
        exits = []
        for pos in list(self.adapter.positions()):
            if pos.symbol != symbol:
                continue
            hit_sl = pos.stop_loss is not None and (
                price <= pos.stop_loss if pos.side is Side.BUY
                else price >= pos.stop_loss)
            hit_tp = pos.take_profit is not None and (
                price >= pos.take_profit if pos.side is Side.BUY
                else price <= pos.take_profit)
            if hit_sl or hit_tp:
                reason = "stop-loss" if hit_sl else "take-profit"
                try:
                    res = self.adapter.close_position(symbol, reason)
                    exits.append(res)
                    self._log("AUTO_EXIT", f"{symbol} {reason} "
                                           f"pnl-check price={price}")
                except DisconnectedError:
                    self._log("AUTO_EXIT_FAIL",
                              f"{symbol} disconnect — exit pending")
        return exits

    def modify(self, broker_order_id: str, **kw) -> OrderResult:
        return self.adapter.modify_order(broker_order_id, **kw)

    def cancel(self, broker_order_id: str) -> OrderResult:
        return self.adapter.cancel_order(broker_order_id)

    def reconcile(self) -> dict:
        """Reconnect ke baad UNKNOWN orders ki asal sthiti broker se."""
        out = {}
        for client_id, broker_id in list(self._pending_unknown.items()):
            if broker_id:
                out[client_id] = self.adapter.order_status(
                    broker_id).status.value
            else:
                # Broker id hi nahi mila tha — order confirm nahi hua,
                # customer ko saaf UNKNOWN dikhega, auto-resend nahi.
                out[client_id] = OrderStatus.UNKNOWN.value
            del self._pending_unknown[client_id]
        return out

    def snapshot(self) -> dict:
        return {
            "customer_id": self.customer_id,
            "country": self.country,
            "country_status": self.registry.status(self.country).value,
            "mode": "live" if self.adapter.is_live else "sandbox",
            "auto_on": self.auto_on,
            "consent": self.consent,
            "kill_switch": self.kill_switch,
            "balance": self.adapter.account_balance(),
            "positions": [
                {"symbol": p.symbol, "side": p.side.value,
                 "quantity": p.quantity, "entry": p.entry_price,
                 "stop_loss": p.stop_loss, "take_profit": p.take_profit}
                for p in self.adapter.positions()],
            "history": self.adapter.trade_history(),
            "risk_config": self.risk.config.__dict__,
            "events": [{"kind": e.kind, "detail": e.detail}
                       for e in self.events[-50:]],
        }

"""Kabir One Bot — Sandbox broker adapter (mock only, 13 Dec 2026).

Phase 1 urgent-order deliverable D: order place/modify/cancel,
stop-loss, max exposure, daily loss limit, kill switch, duplicate /
failed / network-disconnect handling. NO live trading, NO network,
NO withdrawal permission, customer funds never held here.
Live activation requires: country VERIFIED + broker written API/
automation permission + all tests pass + owner live approval.
"""
from __future__ import annotations
from dataclasses import dataclass, field

class SandboxError(Exception): pass
class Disconnected(SandboxError): pass
class DuplicateOrder(SandboxError): pass
class RiskBlocked(SandboxError): pass

@dataclass
class Order:
    client_order_id: str
    symbol: str
    side: str            # BUY / SELL
    qty: float
    price: float
    stop_loss: float
    status: str = "OPEN"  # OPEN / MODIFIED / CANCELLED / CLOSED / FAILED
    mode: str = "SANDBOX"

@dataclass
class SandboxBroker:
    capital: float = 10000.0
    max_exposure_pct: float = 25.0
    max_daily_loss_pct: float = 8.0
    risk_per_trade_pct: float = 4.0
    connected: bool = True
    kill_switch: bool = False
    withdrawal_permission: bool = False   # hamesha OFF
    daily_loss: float = 0.0
    orders: dict = field(default_factory=dict)
    audit: list = field(default_factory=list)

    def _log(self, event, oid=""):
        self.audit.append({"event": event, "order": oid, "mode": "SANDBOX"})

    def exposure(self):
        return sum(o.qty * o.price for o in self.orders.values()
                   if o.status in ("OPEN", "MODIFIED"))

    def place(self, client_order_id, symbol, side, qty, price, stop_loss):
        if not self.connected:
            self._log("PLACE_BLOCKED_DISCONNECTED", client_order_id)
            raise Disconnected("broker disconnected — order not sent")
        if self.kill_switch:
            self._log("PLACE_BLOCKED_KILL_SWITCH", client_order_id)
            raise RiskBlocked("kill switch ON — new orders blocked")
        if client_order_id in self.orders:
            self._log("PLACE_BLOCKED_DUPLICATE", client_order_id)
            raise DuplicateOrder("duplicate client_order_id blocked")
        if side not in ("BUY", "SELL") or qty <= 0 or price <= 0:
            raise SandboxError("invalid order fields")
        # Stop-loss lazmi aur sahi disha mein
        if side == "BUY" and not (0 < stop_loss < price):
            raise RiskBlocked("BUY stop-loss must be below price")
        if side == "SELL" and not (stop_loss > price):
            raise RiskBlocked("SELL stop-loss must be above price")
        risk_amount = abs(price - stop_loss) * qty
        if risk_amount > self.capital * self.risk_per_trade_pct / 100:
            raise RiskBlocked("per-trade risk limit exceeded")
        if self.daily_loss >= self.capital * self.max_daily_loss_pct / 100:
            raise RiskBlocked("daily loss limit hit — day closed")
        if self.exposure() + qty * price > self.capital * self.max_exposure_pct / 100:
            raise RiskBlocked("maximum exposure cap exceeded")
        o = Order(client_order_id, symbol, side, qty, price, stop_loss)
        self.orders[client_order_id] = o
        self._log("PLACED", client_order_id)
        return o

    def modify(self, client_order_id, new_stop_loss=None, new_qty=None):
        if not self.connected:
            raise Disconnected("broker disconnected — modify not sent")
        o = self.orders.get(client_order_id)
        if o is None or o.status not in ("OPEN", "MODIFIED"):
            raise SandboxError("order not modifiable")
        if new_stop_loss is not None:
            if o.side == "BUY" and not (0 < new_stop_loss < o.price):
                raise RiskBlocked("modified BUY stop-loss invalid")
            if o.side == "SELL" and not (new_stop_loss > o.price):
                raise RiskBlocked("modified SELL stop-loss invalid")
            o.stop_loss = new_stop_loss
        if new_qty is not None:
            if new_qty <= 0:
                raise SandboxError("qty must be positive")
            others = self.exposure() - o.qty * o.price
            if others + new_qty * o.price > self.capital * self.max_exposure_pct / 100:
                raise RiskBlocked("maximum exposure cap exceeded on modify")
            o.qty = new_qty
        o.status = "MODIFIED"
        self._log("MODIFIED", client_order_id)
        return o

    def cancel(self, client_order_id):
        if not self.connected:
            raise Disconnected("broker disconnected — cancel not sent, retry on reconnect")
        o = self.orders.get(client_order_id)
        if o is None:
            raise SandboxError("unknown order")
        if o.status == "CANCELLED":
            return o  # idempotent
        o.status = "CANCELLED"
        self._log("CANCELLED", client_order_id)
        return o

    def record_loss(self, amount):
        self.daily_loss += abs(amount)
        if self.daily_loss >= self.capital * self.max_daily_loss_pct / 100:
            self._log("DAILY_LOSS_LIMIT_HIT")
        return self.daily_loss

    def activate_kill_switch(self):
        self.kill_switch = True
        closed = []
        for o in self.orders.values():
            if o.status in ("OPEN", "MODIFIED"):
                o.status = "CLOSED"
                closed.append(o.client_order_id)
        self._log("KILL_SWITCH_ON")
        return closed

    def withdraw(self, amount):
        raise RiskBlocked("withdrawal permission is OFF by design")

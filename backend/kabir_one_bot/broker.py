"""Broker adapter interface + sandbox implementation + live hard gate.

Design:
  * BrokerAdapter is the contract every real broker integration must
    implement: OAuth/API authentication abstraction, market-data feed,
    place/modify/cancel, positions, trade history, order status and
    execution confirmation.
  * There is deliberately NO withdraw method anywhere. Withdrawal
    permission is never requested; OAuth scopes containing withdrawal
    are rejected at connect time. Customer funds stay in the
    customer's own broker account.
  * Credentials/tokens never enter this layer as plain values to log:
    authenticate() receives an opaque credential reference (vault id)
    and returns an opaque session reference.
  * LiveBrokerAdapter wraps a real adapter and rejects every order
    unless LiveGate passes (country VERIFIED + broker written
    permission + Owner approval). Today that means: always rejects.
  * SandboxAdapter is a working in-memory broker (matching, fills,
    modify/cancel, disconnect simulation, idempotency) so the real
    engine can be tested end-to-end without money.
"""
from __future__ import annotations

import itertools
import time
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional

from .config import LiveGate


class BrokerError(Exception):
    pass


class DisconnectedError(BrokerError):
    pass


class LiveGateRejected(BrokerError):
    pass


class Side(Enum):
    BUY = "BUY"
    SELL = "SELL"


class OrderStatus(Enum):
    ACCEPTED = "ACCEPTED"
    FILLED = "FILLED"
    PARTIALLY_FILLED = "PARTIALLY_FILLED"
    CANCELLED = "CANCELLED"
    REJECTED = "REJECTED"
    UNKNOWN = "UNKNOWN"          # network gaya — fill ka daava nahi
    CLOSED = "CLOSED"


@dataclass
class Quote:
    symbol: str
    bid: float
    ask: float
    ts: float = field(default_factory=time.time)

    @property
    def mid(self) -> float:
        return (self.bid + self.ask) / 2.0


@dataclass
class OrderRequest:
    client_order_id: str          # idempotency key, lazmi
    symbol: str
    side: Side
    quantity: float
    order_type: str = "MARKET"    # MARKET | LIMIT
    limit_price: Optional[float] = None
    stop_loss: Optional[float] = None
    take_profit: Optional[float] = None


@dataclass
class OrderResult:
    client_order_id: str
    broker_order_id: str
    status: OrderStatus
    filled_quantity: float = 0.0
    fill_price: Optional[float] = None
    message: str = ""


@dataclass
class Position:
    symbol: str
    side: Side
    quantity: float
    entry_price: float
    stop_loss: Optional[float] = None
    take_profit: Optional[float] = None
    client_order_id: str = ""

    def pnl(self, price: float) -> float:
        direction = 1 if self.side is Side.BUY else -1
        return direction * (price - self.entry_price) * self.quantity


FORBIDDEN_SCOPES = ("withdraw", "withdrawal", "transfer", "payout")


class BrokerAdapter(ABC):
    """Contract for a real broker integration (OAuth/API)."""
    is_live: bool = False
    name: str = "abstract"

    def connect(self, credential_ref: str, scopes: tuple = ("trade", "read")) -> str:
        """OAuth/API auth abstraction. credential_ref is a vault id,
        never a raw key. Withdrawal scope = turant reject."""
        bad = [s for s in scopes
               if any(f in s.lower() for f in FORBIDDEN_SCOPES)]
        if bad:
            raise BrokerError(f"Withdrawal/transfer scope band hai: {bad}")
        if not credential_ref:
            raise BrokerError("credential_ref (vault id) lazmi hai")
        return self._authenticate(credential_ref, scopes)

    @abstractmethod
    def _authenticate(self, credential_ref: str, scopes: tuple) -> str: ...

    @abstractmethod
    def market_data(self, symbol: str) -> Quote: ...

    @abstractmethod
    def place_order(self, req: OrderRequest) -> OrderResult: ...

    @abstractmethod
    def modify_order(self, broker_order_id: str, *,
                     stop_loss: Optional[float] = None,
                     take_profit: Optional[float] = None,
                     quantity: Optional[float] = None) -> OrderResult: ...

    @abstractmethod
    def cancel_order(self, broker_order_id: str) -> OrderResult: ...

    @abstractmethod
    def close_position(self, symbol: str, reason: str = "") -> OrderResult: ...

    @abstractmethod
    def positions(self) -> list[Position]: ...

    @abstractmethod
    def trade_history(self) -> list[dict]: ...

    @abstractmethod
    def order_status(self, broker_order_id: str) -> OrderResult: ...

    @abstractmethod
    def account_balance(self) -> float: ...


class SandboxAdapter(BrokerAdapter):
    """Working in-memory sandbox broker. No money, no network."""
    is_live = False
    name = "sandbox"

    def __init__(self, balance: float = 100_000.0):
        self._balance = balance
        self._prices: dict[str, Quote] = {}
        self._orders: dict[str, OrderResult] = {}
        self._by_client_id: dict[str, str] = {}
        self._positions: dict[str, Position] = {}
        self._history: list[dict] = []
        self._seq = itertools.count(1)
        self.connected = True
        self.session_ref: Optional[str] = None

    # -- test/feed control -------------------------------------------------
    def set_price(self, symbol: str, price: float, spread: float = 0.0) -> None:
        self._prices[symbol] = Quote(symbol, price - spread / 2,
                                     price + spread / 2)

    def disconnect(self) -> None:
        self.connected = False

    def reconnect(self) -> None:
        self.connected = True

    def _require(self) -> None:
        if not self.connected:
            raise DisconnectedError("Broker connection kata hua hai")

    # -- BrokerAdapter ------------------------------------------------------
    def _authenticate(self, credential_ref: str, scopes: tuple) -> str:
        self.session_ref = f"sandbox-session-{next(self._seq)}"
        return self.session_ref

    def market_data(self, symbol: str) -> Quote:
        self._require()
        if symbol not in self._prices:
            raise BrokerError(f"{symbol} ka price feed nahi hai")
        return self._prices[symbol]

    def place_order(self, req: OrderRequest) -> OrderResult:
        self._require()
        if not req.client_order_id:
            raise BrokerError("client_order_id lazmi hai (idempotency)")
        if req.client_order_id in self._by_client_id:
            # Duplicate: wahi purana result, naya order nahi.
            return self._orders[self._by_client_id[req.client_order_id]]
        quote = self.market_data(req.symbol)
        fill = quote.ask if req.side is Side.BUY else quote.bid
        if req.order_type == "LIMIT" and req.limit_price is not None:
            crosses = (fill <= req.limit_price if req.side is Side.BUY
                       else fill >= req.limit_price)
            if not crosses:
                result = OrderResult(req.client_order_id,
                                     f"SBX-{next(self._seq)}",
                                     OrderStatus.ACCEPTED,
                                     message="Limit order book mein hai")
                self._store(req, result)
                return result
            fill = req.limit_price
        result = OrderResult(req.client_order_id, f"SBX-{next(self._seq)}",
                             OrderStatus.FILLED, req.quantity, fill,
                             "Sandbox fill confirm")
        self._store(req, result)
        self._positions[req.symbol] = Position(
            req.symbol, req.side, req.quantity, fill,
            req.stop_loss, req.take_profit, req.client_order_id)
        self._history.append({"event": "FILL", "symbol": req.symbol,
                              "side": req.side.value, "qty": req.quantity,
                              "price": fill,
                              "broker_order_id": result.broker_order_id})
        return result

    def _store(self, req: OrderRequest, result: OrderResult) -> None:
        self._orders[result.broker_order_id] = result
        self._by_client_id[req.client_order_id] = result.broker_order_id

    def modify_order(self, broker_order_id: str, *, stop_loss=None,
                     take_profit=None, quantity=None) -> OrderResult:
        self._require()
        result = self._orders.get(broker_order_id)
        if result is None:
            raise BrokerError("Order nahi mila")
        for pos in self._positions.values():
            if pos.client_order_id == result.client_order_id:
                if stop_loss is not None:
                    pos.stop_loss = stop_loss
                if take_profit is not None:
                    pos.take_profit = take_profit
        self._history.append({"event": "MODIFY",
                              "broker_order_id": broker_order_id,
                              "stop_loss": stop_loss,
                              "take_profit": take_profit})
        return result

    def cancel_order(self, broker_order_id: str) -> OrderResult:
        self._require()
        result = self._orders.get(broker_order_id)
        if result is None:
            raise BrokerError("Order nahi mila")
        if result.status is OrderStatus.ACCEPTED:
            result.status = OrderStatus.CANCELLED
        self._history.append({"event": "CANCEL",
                              "broker_order_id": broker_order_id,
                              "status": result.status.value})
        return result

    def close_position(self, symbol: str, reason: str = "") -> OrderResult:
        self._require()
        pos = self._positions.pop(symbol, None)
        if pos is None:
            raise BrokerError(f"{symbol} par khuli position nahi")
        quote = self.market_data(symbol)
        exit_price = quote.bid if pos.side is Side.BUY else quote.ask
        pnl = pos.pnl(exit_price)
        self._balance += pnl
        result = OrderResult(pos.client_order_id, f"SBX-{next(self._seq)}",
                             OrderStatus.CLOSED, pos.quantity, exit_price,
                             f"Band: {reason} pnl={pnl:.2f}")
        self._history.append({"event": "CLOSE", "symbol": symbol,
                              "price": exit_price, "pnl": pnl,
                              "reason": reason})
        return result

    def positions(self) -> list[Position]:
        return list(self._positions.values())

    def trade_history(self) -> list[dict]:
        return list(self._history)

    def order_status(self, broker_order_id: str) -> OrderResult:
        self._require()
        result = self._orders.get(broker_order_id)
        if result is None:
            raise BrokerError("Order nahi mila")
        return result

    def account_balance(self) -> float:
        return self._balance


class LiveBrokerAdapter(BrokerAdapter):
    """Hard gate in front of a real broker adapter.

    Every order-placing call first checks LiveGate for the customer's
    country. Until country VERIFIED + broker written permission +
    Owner approval all exist, live orders are rejected in code —
    there is no config/env switch that bypasses this.
    """
    is_live = True

    def __init__(self, inner: BrokerAdapter, gate: LiveGate, country: str):
        self.inner = inner
        self.gate = gate
        self.country = country
        self.name = f"live:{inner.name}"

    def _guard(self) -> None:
        ok, reasons = self.gate.check(self.country)
        if not ok:
            raise LiveGateRejected("LIVE band hai: " + "; ".join(reasons))

    def _authenticate(self, credential_ref: str, scopes: tuple) -> str:
        return self.inner.connect(credential_ref, scopes)

    def market_data(self, symbol: str) -> Quote:
        return self.inner.market_data(symbol)

    def place_order(self, req: OrderRequest) -> OrderResult:
        self._guard()
        return self.inner.place_order(req)

    def modify_order(self, broker_order_id: str, **kw) -> OrderResult:
        self._guard()
        return self.inner.modify_order(broker_order_id, **kw)

    def cancel_order(self, broker_order_id: str) -> OrderResult:
        # Cancel/close hamesha allowed — risk kam karna kabhi band nahi.
        return self.inner.cancel_order(broker_order_id)

    def close_position(self, symbol: str, reason: str = "") -> OrderResult:
        return self.inner.close_position(symbol, reason)

    def positions(self) -> list[Position]:
        return self.inner.positions()

    def trade_history(self) -> list[dict]:
        return self.inner.trade_history()

    def order_status(self, broker_order_id: str) -> OrderResult:
        return self.inner.order_status(broker_order_id)

    def account_balance(self) -> float:
        return self.inner.account_balance()

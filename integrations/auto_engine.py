"""
Kabir One Bot — Automated Trading Engine v1 (Paper/Demo; Live TAALA)

Kabir final plan 12 Dec 2026:
  * India: sirf Paper Trading. International: legal + broker approval
    ke baad hi Live. Approval bina live har jagah DISABLED.
  * Customer apna eligible broker/exchange account connect karega,
    explicit permission (ConsentGate) ke baad hi auto Buy/Sell.
  * Risk discipline 4%, Objective setting 7% — ye system parameters
    hain, guaranteed profit NAHI.
  * Automatic Stop Loss, Target, Position Sizing, Risk Management,
    Emergency Kill Switch, Dashboard ON/OFF, Order History, P&L,
    Trade Logs, Account Monitoring.
  * API keys encrypted (KeyVault), withdrawal permission kabhi nahi.
  * Paper / Demo / Live teeno alag mode, alag consent, alag taala.

Engine signal leta hai (UP / DOWN / WAIT + objective/risk level),
position size capital aur 4% risk hisaab se tay karta hai, phir
maujooda gate kram se order bhejta hai:
  GeoBlock -> ConsentGate -> KillSwitch -> RiskGuard -> Adapter -> Log

Paper mode mein PaperAdapter virtual order bharta hai aur price feed
par SL/Target hit, manual OFF, P&L — poora lifecycle chalta hai.
Demo mode mein wahi engine OANDA/IG/Binance/cTrader demo adapter ko
order dega jab account-owner token milega. Live mode code mein band
hai: mode='live' maangne par LiveLockedError, aur GeoBlock bhi
approval bina har desh ko DISABLED deta hai. India live hamesha block.

Standard library only. Koi network, account ya key import/test ke
liye nahi chahiye.
"""

from __future__ import annotations

import itertools
import math
import time
from dataclasses import dataclass, field, asdict
from typing import Any, Optional

from .core import (ALLOW, BLOCK, WAIT, DISABLED, AccountState, ConsentGate,
                   Decision, GeoBlock, KillSwitch, OrderIntent, OrderLog,
                   OrderPipeline, RiskGuard)
from .adapters.base import AdapterBase, LiveLockedError
from .risk_engine import RiskEngine, close_position_verified

MODES = ("paper", "demo", "live")
RISK_PCT = 4.0        # Kabir discipline: per-trade risk 4%
OBJECTIVE_PCT = 7.0   # Objective setting 7% (parameter, guarantee nahi)


# --------------------------------------------------------------------------
# Signal — strategy/ChatGPT module ka integration point
# --------------------------------------------------------------------------

@dataclass
class Signal:
    """Strategy module (ChatGPT coding ya SignalEngine) sirf ye deta hai.
    Engine uske aage ka saara kaam — sizing, gate, order, lifecycle —
    khud karta hai. Signal dene wala order nahi laga sakta."""
    instrument: str                 # e.g. 'XAU_USD', 'BTCUSDT', 'BANKNIFTY'
    direction: str                  # 'UP' | 'DOWN' | 'WAIT'
    entry_price: float              # signal ke samay ka reference price
    objective_level: Optional[float] = None   # target price (na ho to 7% hisaab)
    risk_level: Optional[float] = None        # stop-loss price (na ho to 4% hisaab)
    product: str = "forex"          # forex | cfd | crypto_spot | index
    note: str = ""
    client_order_id: str = ""       # duplicate rok ki pehchan
    contract_id: str = ""           # broker ka asal contract/symbol id
    lot_size: Optional[float] = None
    tick_size: Optional[float] = None
    market_snapshot: Any = None     # market_data.MarketSnapshot (lazmi)


@dataclass
class Position:
    order_id: str
    customer_id: str
    broker: str
    mode: str
    instrument: str
    direction: str                  # UP / DOWN
    quantity: float
    entry_price: float
    stop_loss_price: float
    objective_price: float
    notional: float                 # capital use (account currency)
    risk_amount: float              # SL hit par nuksaan seema
    objective_amount: float         # target hit par lakshya rakam
    status: str = "OPEN"            # OPEN | SL_HIT | TARGET_HIT | MANUAL_OFF | KILL_SWITCH
    exit_price: Optional[float] = None
    pnl: float = 0.0
    opened_at: float = field(default_factory=time.time)
    closed_at: Optional[float] = None


# --------------------------------------------------------------------------
# PaperAdapter — virtual bharai, asal broker nahi
# --------------------------------------------------------------------------

class PaperAdapter(AdapterBase):
    """Paper mode ka adapter. Koi network nahi, koi asal paisa nahi.
    Order turant virtual fill hota hai signal ke entry price par."""
    broker = "paper"
    demo_host = "paper://virtual"
    live_host = ""
    demo_modes = ("paper",)
    real_transport_order_possible = False  # virtual, network nahi

    def __init__(self) -> None:
        super().__init__(mode="paper")
        self._ids = itertools.count(1)
        self.orders: dict = {}

    def place_order(self, intent: OrderIntent) -> dict:
        blocked = self._guard()
        if blocked:
            return blocked
        oid = "PAPER-%04d" % next(self._ids)
        self.orders[oid] = asdict(intent)
        return {"status": "FILLED_PAPER", "broker": self.broker,
                "mode": "paper", "order_id": oid, "network_call": False,
                "accepted": True, "filled": True, "protected": True,
                "fill_verified": True, "protection_verified": True,
                "order_state": "PROTECTED", "broker_order_id": oid,
                "note": "virtual fill, asal broker order NAHI"}

    def close_position(self, order_id: str, exit_price: float) -> dict:
        """Paper position band + verify saboot. Anjaan order_id par
        verified jawab nahi milega (fail closed)."""
        if order_id not in self.orders:
            return {"status": "CLOSE_REJECTED", "order_id": order_id,
                    "verified": False, "network_call": False,
                    "reason": "paper order record mein nahi hai"}
        self.orders[order_id]["closed_at_exit_price"] = exit_price
        return {"status": "CLOSED_PAPER", "broker": self.broker,
                "mode": "paper", "order_id": order_id, "verified": True,
                "exit_price": exit_price, "network_call": False}


# --------------------------------------------------------------------------
# Position sizing — 4% risk / 7% objective hisaab
# --------------------------------------------------------------------------

def size_position(capital: float, signal: Signal,
                  capital_choice_pct: float = 15.0) -> dict:
    # (lot/tick jaanch neeche hai; quantity lot se neeche gol hogi)
    """Capital se position size tay karo.

    Niyam (Kabir discipline):
      * Risk rakam = capital ka 4% (₹10 lakh par ₹40,000)
      * Objective rakam = capital ka 7% (₹10 lakh par ₹70,000)
      * Capital use = capital ka 15% ya 25% choice
      * SL/target price signal de to wahi, na de to entry se
        risk/objective rakam ke hisaab se price doori niklegi.
    Quantity is prakar ki SL hit par nuksaan risk rakam se zyada na ho
    aur notional capital choice se zyada na ho — dono mein jo chhota.
    """
    if not isinstance(capital, (int, float)) or not math.isfinite(capital) \
            or capital <= 0:
        raise ValueError("capital sahi positive number chahiye")
    if capital_choice_pct not in (15.0, 25.0):
        raise ValueError("capital choice 15 ya 25 percent hi hogi")
    for label, value in (("entry_price", signal.entry_price),
                         ("objective_level", signal.objective_level),
                         ("risk_level", signal.risk_level),
                         ("lot_size", signal.lot_size),
                         ("tick_size", signal.tick_size)):
        if value is not None and (not isinstance(value, (int, float))
                                  or not math.isfinite(value) or value <= 0):
            raise ValueError("%s sahi positive number chahiye" % label)
    if signal.direction not in ("UP", "DOWN"):
        raise ValueError("WAIT signal par position nahi banti")
    if signal.entry_price <= 0:
        raise ValueError("entry_price > 0 chahiye")
    risk_amount = capital * RISK_PCT / 100.0
    objective_amount = capital * OBJECTIVE_PCT / 100.0
    capital_use = capital * capital_choice_pct / 100.0
    sign = 1.0 if signal.direction == "UP" else -1.0

    # Quantity pehle capital use se, phir SL doori se seemit.
    qty_by_capital = capital_use / signal.entry_price
    if signal.risk_level is not None:
        sl_distance = abs(signal.entry_price - signal.risk_level)
        if sl_distance <= 0:
            raise ValueError("risk_level entry se alag hona chahiye")
        qty_by_risk = risk_amount / sl_distance
        quantity = min(qty_by_capital, qty_by_risk)
    else:
        quantity = qty_by_capital
    # Lot size: quantity neeche ki ore lot gunaank par — upar gol
    # karne se risk/capital seema paar ho sakti hai.
    if signal.lot_size:
        lots = math.floor(quantity / signal.lot_size + 1e-9)
        if lots < 1:
            raise ValueError(
                "lot size %r itna bada hai ki 4%% risk / capital seema "
                "ke andar ek lot bhi nahi aata: order BLOCK"
                % signal.lot_size)
        quantity = lots * signal.lot_size
    if quantity <= 0 or not math.isfinite(quantity):
        raise ValueError("quantity sahi nahi bani: order BLOCK")
    notional = quantity * signal.entry_price
    # Asal risk rakam quantity ke hisaab se (SL doori di ho to kam ho sakta hai)
    if signal.risk_level is not None:
        actual_risk = quantity * abs(signal.entry_price - signal.risk_level)
        stop_loss = signal.risk_level
    else:
        actual_risk = risk_amount
        stop_loss = signal.entry_price - sign * (risk_amount / quantity)
    if signal.objective_level is not None:
        objective = signal.objective_level
        actual_objective = quantity * abs(objective - signal.entry_price)
    else:
        actual_objective = objective_amount * (notional / capital_use) \
            if capital_use else objective_amount
        objective = signal.entry_price + sign * (actual_objective / quantity)
    # Tick size: SL entry se door ki ore, objective bhi door ki ore
    # gol karo taaki risk seema paar na ho aur objective 7% ke andar
    # rahe; phir asal rakam dobara hisaab karo.
    if signal.tick_size:
        tick = signal.tick_size
        if signal.direction == "UP":
            stop_loss = math.floor(stop_loss / tick + 1e-9) * tick
            objective = math.floor(objective / tick + 1e-9) * tick
        else:
            stop_loss = math.ceil(stop_loss / tick - 1e-9) * tick
            objective = math.ceil(objective / tick - 1e-9) * tick
        # Golai se risk/objective seema paar ho to quantity ghatao —
        # seema kabhi paar nahi hogi, order chhota ho jayega.
        sl_distance = abs(signal.entry_price - stop_loss)
        obj_distance = abs(objective - signal.entry_price)
        if sl_distance <= 0 or obj_distance <= 0:
            raise ValueError("tick golai ke baad SL/objective entry par "
                             "aa gaya: BLOCK")
        quantity = min(quantity, risk_amount / sl_distance,
                       objective_amount / obj_distance)
        if signal.lot_size:
            lots = math.floor(quantity / signal.lot_size + 1e-9)
            if lots < 1:
                raise ValueError("tick/lot ke baad ek lot bhi seema "
                                 "mein nahi: BLOCK")
            quantity = lots * signal.lot_size
        notional = quantity * signal.entry_price
        actual_risk = quantity * sl_distance
        actual_objective = quantity * obj_distance
    if actual_risk > risk_amount + 1e-6:
        raise ValueError("asal risk 4% seema paar: BLOCK")
    if actual_objective > objective_amount + 1e-6:
        raise ValueError("objective rakam 7% seema paar: BLOCK")
    return {
        "quantity": quantity,
        "notional": notional,
        "capital_use_limit": capital_use,
        "risk_amount": actual_risk,
        "risk_limit": risk_amount,
        "objective_amount": actual_objective,
        "objective_limit": objective_amount,
        "stop_loss_price": stop_loss,
        "objective_price": objective,
    }


# --------------------------------------------------------------------------
# AutoEngine — ON/OFF, signal, order lifecycle, P&L, monitoring
# --------------------------------------------------------------------------

class AutoEngine:
    """Ek customer, ek broker connection, ek mode ke liye auto engine.

    Mode taala:
      * paper — India samet har jagah (restricted suchi chhodkar),
        virtual paisa, PaperAdapter.
      * demo — broker demo/testnet adapter, account-owner token ke baad.
      * live — code mein BAND. mode='live' par LiveLockedError.
        Approval + Kabir ki antim likhit haan ke baad alag badlaav se
        khulega, sirf anumati wale desh/broker ke liye.
    """

    def __init__(self, customer_id: str, broker: str, mode: str,
                 country: str, capital: float, adapter: Any,
                 capital_choice_pct: float = 15.0,
                 max_daily_loss_pct: float = 8.0,
                 max_trades_per_day: int = 4,
                 approved_live_countries: Optional[set] = None) -> None:
        if mode not in MODES:
            raise ValueError("mode paper/demo/live mein se ek ho")
        if mode == "live":
            raise LiveLockedError(
                "Live Auto-Trading code mein band hai. Legal + broker "
                "approval aur Kabir ki antim likhit haan ke baad hi "
                "alag badlaav se khulega. India mein sirf Paper.")
        if country.upper() == "IN" and mode != "paper":
            raise LiveLockedError(
                "India: sirf Paper Trading. Demo/Live India customer ke "
                "liye band hai (offshore forex/CFD live anumati nahi).")
        self.customer_id = customer_id
        self.broker = broker
        self.mode = mode
        self.country = country.upper()
        self.capital = capital
        self.adapter = adapter
        self.auto_on = False            # Dashboard ON/OFF, default OFF
        self.positions: list = []
        self.history: list = []         # band hue order (Order History)
        self.log = OrderLog()
        self.geo = GeoBlock(approved_live_countries)
        self.consent = ConsentGate()
        self.kill = KillSwitch()
        self.risk = RiskGuard(risk_per_trade_pct=RISK_PCT,
                              capital_choice_pct=capital_choice_pct,
                              max_exposure_pct=25.0,
                              max_daily_loss_pct=max_daily_loss_pct,
                              max_trades_per_day=max_trades_per_day)
        self.pipeline = OrderPipeline(self.geo, self.consent, self.kill,
                                      self.risk, self.log)
        self.day_pnl = 0.0
        self.trades_today = 0
        self.capital_choice_pct = capital_choice_pct
        # 14va module: risk engine har order se pehle poora faisla
        # dega (snapshot/duplicate/auto/consent/kill/risk).
        self.risk_engine = RiskEngine(
            capital_choice_pct=capital_choice_pct,
            max_daily_loss_pct=max_daily_loss_pct,
            max_trades_per_day=max_trades_per_day)
        self._client_seq = itertools.count(1)

    # -- Dashboard controls --
    def set_auto(self, on: bool, by: str = "customer") -> dict:
        """Customer Dashboard se Auto Trading ON/OFF. OFF karte hi naye
        order band; khuli position SL/Target/manual se band hogi."""
        self.auto_on = bool(on)
        self.log.record("auto_switch", {"on": self.auto_on, "by": by,
                                        "mode": self.mode})
        return {"auto_on": self.auto_on, "mode": self.mode}

    def grant_consent(self, terms_version: str = "v1") -> None:
        self.consent.grant(self.customer_id, self.broker, self.mode,
                           terms_version)
        self.log.record("consent_granted", {"broker": self.broker,
                                            "mode": self.mode,
                                            "terms": terms_version})

    def revoke_consent(self) -> None:
        self.consent.revoke(self.customer_id, self.broker, self.mode)
        self.auto_on = False
        self.log.record("consent_revoked", {"broker": self.broker,
                                            "mode": self.mode})

    def emergency_stop(self, reason: str = "customer kill switch",
                       by: str = "customer",
                       exit_prices: Optional[dict] = None) -> dict:
        """Kill Switch: naye order turant band + khuli position band
        karne ki koshish adapter se, verify ke saath.

        Position tabhi band maani jayegi jab adapter ka close jawab
        sahi order_id + verified=True ke saath aaye. Verify na ho to
        position khuli rahegi, record mein CLOSE_UNVERIFIED likhega,
        aur naye order phir bhi band rahenge (kill laga hai).
        """
        self.kill.engage(reason, by, customer_id=self.customer_id)
        self.auto_on = False
        closed, unverified = [], []
        for pos in list(self.positions):
            exit_price = (exit_prices or {}).get(pos.order_id,
                                                 pos.entry_price)
            check = close_position_verified(self.adapter, pos.order_id,
                                            exit_price)
            self.log.record("kill_close_check", check)
            if check["verified"]:
                closed.append(self._close(pos, exit_price, "KILL_SWITCH"))
            else:
                unverified.append(check)
        self.log.record("kill_switch", {"reason": reason, "by": by,
                                        "closed": len(closed),
                                        "unverified": len(unverified)})
        return {"status": "KILL_SWITCH_ENGAGED",
                "closed_positions": closed,
                "unverified_closes": unverified,
                "open_positions": len(self.positions),
                "new_orders_blocked": True}

    def release_kill_switch(self, by: str = "customer") -> None:
        self.kill.release(by, customer_id=self.customer_id)
        self.log.record("kill_switch_released", {"by": by})

    # -- Account monitoring --
    def account_state(self) -> AccountState:
        exposure = sum(p.notional for p in self.positions)
        return AccountState(balance=self.capital + self.day_pnl,
                            open_exposure=exposure,
                            day_pnl=self.day_pnl,
                            trades_today=self.trades_today)

    def monitoring(self) -> dict:
        acct = self.account_state()
        return {
            "customer_id": self.customer_id, "broker": self.broker,
            "mode": self.mode, "country": self.country,
            "auto_on": self.auto_on,
            "capital": self.capital, "balance": acct.balance,
            "open_exposure": acct.open_exposure,
            "exposure_cap_25pct": acct.balance * 0.25,
            "day_pnl": self.day_pnl, "trades_today": self.trades_today,
            "open_positions": [asdict(p) for p in self.positions],
            "risk_pct": RISK_PCT, "objective_pct": OBJECTIVE_PCT,
            "risk_amount_limit": acct.balance * RISK_PCT / 100.0,
            "objective_amount": acct.balance * OBJECTIVE_PCT / 100.0,
            "live_status": "DISABLED — legal + broker approval pending",
        }

    # -- Signal -> auto order --
    def on_signal(self, signal: Signal, market_snapshot: Any = None,
                  now: Optional[float] = None) -> dict:
        """Signal aate hi: ON hai? WAIT hai? snapshot fresh hai?
        sizing, risk engine, gate, order, position — isi kram mein.
        Snapshot bina / stale ho to order BLOCK, adapter tak nahi."""
        self.log.record("signal", {k: v for k, v in asdict(signal).items()
                                   if k != "market_snapshot"})
        if signal.direction == "WAIT":
            self.log.record("signal_wait", {"instrument": signal.instrument})
            return {"status": WAIT, "reasons": ["WAIT signal: koi order nahi"],
                    "adapter_called": False}
        if not self.auto_on:
            return {"status": BLOCK,
                    "reasons": ["Auto Trading OFF hai (Dashboard switch)"],
                    "adapter_called": False}
        snapshot = market_snapshot if market_snapshot is not None \
            else signal.market_snapshot
        # Lot/tick/contract snapshot se bhi aa sakte hain; signal par
        # diye hon to wahi, warna snapshot ke — dono hon aur alag
        # hon to risk engine contract jaanch mein pakdega.
        if signal.lot_size is None and snapshot is not None:
            signal.lot_size = getattr(snapshot, "lot_size", None)
        if signal.tick_size is None and snapshot is not None:
            signal.tick_size = getattr(snapshot, "tick_size", None)
        try:
            sizing = size_position(self.capital, signal,
                                   self.capital_choice_pct)
        except ValueError as exc:
            self.log.record("sizing_blocked", {"reason": str(exc)})
            return {"status": BLOCK, "reasons": [str(exc)],
                    "adapter_called": False}
        client_order_id = str(signal.client_order_id or "").strip() or \
            "%s-%s-%06d" % (self.customer_id, self.mode,
                            next(self._client_seq))
        intent = OrderIntent(
            customer_id=self.customer_id, broker=self.broker,
            instrument=signal.instrument, direction=signal.direction,
            quantity=sizing["quantity"], notional=sizing["notional"],
            risk_amount=sizing["risk_amount"],
            stop_loss_price=sizing["stop_loss_price"],
            objective_price=sizing["objective_price"],
            product=signal.product, mode=self.mode, country=self.country,
            entry_price=signal.entry_price,
            objective_amount=sizing["objective_amount"],
            client_order_id=client_order_id,
            contract_id=signal.contract_id or
            (getattr(snapshot, "contract_id", "") or ""),
            lot_size=signal.lot_size, tick_size=signal.tick_size)
        decision = self.risk_engine.evaluate(
            intent, self.account_state(), auto_on=self.auto_on,
            consent_decision=self.consent.check(self.customer_id,
                                                self.broker, self.mode),
            kill_decision=self.kill.check(self.customer_id),
            market_snapshot=snapshot, now=now)
        self.log.record("risk_decision",
                        {"status": decision.status,
                         "reasons": decision.reasons,
                         "client_order_id": client_order_id})
        if not decision.allowed:
            return {"status": decision.status,
                    "reasons": decision.reasons, "adapter_called": False,
                    "client_order_id": client_order_id}
        result = self.pipeline.submit(
            intent, self.account_state(), self.adapter,
            market_snapshot=snapshot, require_market_snapshot=True,
            auto_on=self.auto_on, now=now)
        if result.get("adapter_called") and \
                str(result.get("status", "")).startswith(("FILLED", "SENT")):
            pos = Position(
                order_id=result["result"].get("order_id", "ORDER"),
                customer_id=self.customer_id, broker=self.broker,
                mode=self.mode, instrument=signal.instrument,
                direction=signal.direction, quantity=sizing["quantity"],
                entry_price=signal.entry_price,
                stop_loss_price=sizing["stop_loss_price"],
                objective_price=sizing["objective_price"],
                notional=sizing["notional"],
                risk_amount=sizing["risk_amount"],
                objective_amount=sizing["objective_amount"])
            self.positions.append(pos)
            self.trades_today += 1
            self.log.record("position_opened", asdict(pos))
            result["position"] = asdict(pos)
            result["sizing"] = sizing
        return result

    # -- Price feed -> SL / Target lifecycle --
    def on_price(self, instrument: str, price: float) -> list:
        """Har nayi keemat par khuli position jaancho: SL ya Target hit
        ho to position band, P&L record, history mein entry."""
        closed = []
        for pos in list(self.positions):
            if pos.instrument != instrument:
                continue
            if pos.direction == "UP":
                if price <= pos.stop_loss_price:
                    closed.append(self._close(pos, pos.stop_loss_price,
                                              "SL_HIT"))
                elif price >= pos.objective_price:
                    closed.append(self._close(pos, pos.objective_price,
                                              "TARGET_HIT"))
            else:  # DOWN
                if price >= pos.stop_loss_price:
                    closed.append(self._close(pos, pos.stop_loss_price,
                                              "SL_HIT"))
                elif price <= pos.objective_price:
                    closed.append(self._close(pos, pos.objective_price,
                                              "TARGET_HIT"))
        return closed

    def manual_off(self, order_id: str, exit_price: float) -> Optional[dict]:
        for pos in list(self.positions):
            if pos.order_id == order_id:
                return self._close(pos, exit_price, "MANUAL_OFF")
        return None

    def _close(self, pos: Position, exit_price: float, reason: str) -> dict:
        sign = 1.0 if pos.direction == "UP" else -1.0
        pos.pnl = sign * (exit_price - pos.entry_price) * pos.quantity
        pos.exit_price = exit_price
        pos.status = reason
        pos.closed_at = time.time()
        self.positions.remove(pos)
        self.history.append(pos)
        self.day_pnl += pos.pnl
        record = asdict(pos)
        self.log.record("position_closed", record)
        return record

    # -- History / P&L / Logs --
    def order_history(self) -> list:
        return [asdict(p) for p in self.history]

    def pnl_summary(self) -> dict:
        wins = [p for p in self.history if p.pnl > 0]
        losses = [p for p in self.history if p.pnl < 0]
        return {
            "mode": self.mode,
            "closed_trades": len(self.history),
            "open_trades": len(self.positions),
            "total_pnl": sum(p.pnl for p in self.history),
            "day_pnl": self.day_pnl,
            "wins": len(wins), "losses": len(losses),
            "note": "Paper/Demo P&L virtual hai; 4% risk aur 7% objective "
                    "parameter hain, guaranteed profit nahi.",
        }

    def trade_logs(self) -> list:
        return self.log.entries


def make_paper_engine(customer_id: str = "demo-customer",
                      country: str = "IN",
                      capital: float = 1000000.0,
                      capital_choice_pct: float = 15.0) -> AutoEngine:
    """India Paper ke liye taiyaar engine: consent + adapter demo-enable
    customer ke spasht kadam se hoga, yahan sirf adapter taiyaar hai."""
    adapter = PaperAdapter()
    adapter.enable_demo()
    return AutoEngine(customer_id=customer_id, broker="paper",
                      mode="paper", country=country, capital=capital,
                      adapter=adapter,
                      capital_choice_pct=capital_choice_pct)

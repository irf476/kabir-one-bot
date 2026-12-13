"""Configurable risk engine.

7% risk ka matlab seedhi 7% exposure NAHI hai:
    risk_amount   = balance * risk_pct%
    qty_by_risk   = risk_amount / |entry - stop_loss|
    qty_by_exposure = (balance * max_exposure_pct%) / entry
    quantity      = min(qty_by_risk, qty_by_exposure)
Isse stop-loss chhoone par nuksan lagbhag risk_amount tak seemit
rehta hai, aur kul exposure cap bhi kabhi nahi tootta.
4% profit sirf target price nikalne ki setting hai — guarantee nahi.
"""
from __future__ import annotations

from dataclasses import dataclass

from .broker import Side
from .config import RiskConfig


@dataclass
class SizingResult:
    allowed: bool
    quantity: float = 0.0
    risk_amount: float = 0.0
    exposure_amount: float = 0.0
    take_profit_price: float = 0.0
    reasons: list = None

    def __post_init__(self):
        if self.reasons is None:
            self.reasons = []


class RiskEngine:
    def __init__(self, config: RiskConfig | None = None):
        self.config = config or RiskConfig()
        errs = self.config.validate()
        if errs:
            raise ValueError("; ".join(errs))
        self.day_start_balance: float | None = None
        self.peak_balance: float | None = None
        self.trades_today = 0

    def update_config(self, **kw) -> RiskConfig:
        """Owner dashboard se settings badalna (validate karke)."""
        new = RiskConfig(**{**self.config.__dict__, **kw})
        errs = new.validate()
        if errs:
            raise ValueError("; ".join(errs))
        self.config = new
        return new

    def note_balance(self, balance: float) -> None:
        if self.day_start_balance is None:
            self.day_start_balance = balance
        self.peak_balance = max(self.peak_balance or balance, balance)

    def halt_reasons(self, balance: float) -> list[str]:
        """Daily-loss / drawdown band ki jaanch."""
        reasons = []
        self.note_balance(balance)
        if self.day_start_balance:
            loss_pct = (self.day_start_balance - balance) \
                / self.day_start_balance * 100
            if loss_pct >= self.config.max_daily_loss_pct:
                reasons.append(
                    f"Daily loss limit {self.config.max_daily_loss_pct}% "
                    f"chhoo gaya ({loss_pct:.2f}%) — aaj band")
        if self.peak_balance:
            dd_pct = (self.peak_balance - balance) / self.peak_balance * 100
            if dd_pct >= self.config.max_drawdown_pct:
                reasons.append(
                    f"Max drawdown {self.config.max_drawdown_pct}% "
                    f"chhoo gaya ({dd_pct:.2f}%) — band")
        if self.trades_today >= self.config.max_trades_per_day:
            reasons.append("Aaj ke max trades poore — naya order band")
        return reasons

    def size_position(self, *, balance: float, entry: float, side: Side,
                      stop_loss: float | None,
                      open_exposure: float = 0.0) -> SizingResult:
        cfg = self.config
        reasons = self.halt_reasons(balance)
        if balance <= 0 or entry <= 0:
            reasons.append("Balance/entry galat hai")
        if cfg.require_stop_loss and stop_loss is None:
            reasons.append("Stop loss lazmi hai")
        if stop_loss is not None:
            if side is Side.BUY and stop_loss >= entry:
                reasons.append("BUY ka stop loss entry se neeche hona chahiye")
            if side is Side.SELL and stop_loss <= entry:
                reasons.append("SELL ka stop loss entry se upar hona chahiye")
        if reasons:
            return SizingResult(False, reasons=reasons)

        risk_amount = balance * cfg.risk_pct / 100.0
        sl_distance = abs(entry - stop_loss)
        qty_by_risk = risk_amount / sl_distance
        exposure_cap = balance * cfg.max_exposure_pct / 100.0
        remaining_exposure = max(0.0, exposure_cap - open_exposure)
        qty_by_exposure = remaining_exposure / entry
        quantity = min(qty_by_risk, qty_by_exposure)
        if quantity <= 0:
            return SizingResult(False, reasons=[
                "Exposure cap bhar gaya — naya order band"])

        # 4% profit target: target rakam se TP price (setting, vaada nahi)
        target_amount = balance * cfg.profit_target_pct / 100.0
        tp_distance = target_amount / quantity
        tp = entry + tp_distance if side is Side.BUY else entry - tp_distance
        return SizingResult(
            True, quantity=quantity,
            risk_amount=quantity * sl_distance,
            exposure_amount=quantity * entry,
            take_profit_price=tp)

"""Kabir One Bot — configuration, country registry and the hard live gate.

Hard rules encoded here (Owner order 13 Dec 2026 15:20 IST):
  * India (IN) is BLOCKED hard — registration/onboarding/payment/ads/live
    all closed. No flag combination opens India in this code.
  * Kenya (KE) is PENDING — first proposed country, live OFF.
  * Every other country is OFF until a VERIFIED approval record exists.
  * Production live orders require ALL THREE: country VERIFIED +
    broker written API/auto-trading permission + Owner live-activation
    approval. Missing any one => live adapter rejects the order.
  * Risk default per new Owner order: Risk 7% / Profit target 4%.
    NOTE: the older model was Risk 4% / Objective 7%. Both values are
    configurable here; defaults follow the newest order and the Owner
    dashboard can change them. 7% is a risk budget, NOT direct account
    exposure — position size is derived from balance + stop-loss
    distance (see risk.py). 4% is a target setting, never a guarantee.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class CountryStatus(Enum):
    VERIFIED = "VERIFIED"
    PENDING = "PENDING"
    BLOCKED = "BLOCKED"
    OFF = "OFF"


@dataclass(frozen=True)
class ApprovalRecord:
    """Evidence record required before a country can become VERIFIED."""
    country: str
    regulator: str = ""
    product_permission_ref: str = ""
    broker_name: str = ""
    broker_licence_ref: str = ""
    broker_written_api_permission_ref: str = ""
    kyc_rules_ref: str = ""
    payment_rules_ref: str = ""
    advertising_rules_ref: str = ""
    legal_opinion_ref: str = ""

    def complete(self) -> bool:
        return all([self.regulator, self.product_permission_ref,
                    self.broker_name, self.broker_licence_ref,
                    self.broker_written_api_permission_ref,
                    self.kyc_rules_ref, self.payment_rules_ref,
                    self.advertising_rules_ref, self.legal_opinion_ref])


@dataclass
class CountryRegistry:
    """Country-wise live configuration. Default = today's truth:
    IN BLOCKED, KE PENDING, everything else OFF, VERIFIED = none."""
    statuses: dict = field(default_factory=lambda: {
        "IN": CountryStatus.BLOCKED,
        "KE": CountryStatus.PENDING,
    })
    approvals: dict = field(default_factory=dict)  # country -> ApprovalRecord

    def status(self, country: str) -> CountryStatus:
        code = (country or "").strip().upper()
        if code == "IN":
            return CountryStatus.BLOCKED  # hard, cannot be overridden
        return self.statuses.get(code, CountryStatus.OFF)

    def set_verified(self, record: ApprovalRecord) -> None:
        code = record.country.strip().upper()
        if code == "IN":
            raise ValueError("India BLOCKED hai — VERIFIED nahi ho sakta")
        if not record.complete():
            raise ValueError("Approval record adhoora hai — VERIFIED nahi")
        self.approvals[code] = record
        self.statuses[code] = CountryStatus.VERIFIED


@dataclass
class LiveGate:
    """The three-lock gate in front of every production live order."""
    registry: CountryRegistry = field(default_factory=CountryRegistry)
    broker_written_permission: bool = False   # broker letter on file
    owner_live_approval: bool = False         # Owner activation approval

    def check(self, country: str) -> tuple[bool, list[str]]:
        reasons: list[str] = []
        status = self.registry.status(country)
        if status is CountryStatus.BLOCKED:
            reasons.append(f"{country}: country BLOCKED (India hard block)")
        elif status is not CountryStatus.VERIFIED:
            reasons.append(f"{country}: country {status.value}, VERIFIED nahi")
        if not self.broker_written_permission:
            reasons.append("Broker ki likhit API/auto-trading permission nahi")
        if not self.owner_live_approval:
            reasons.append("Owner live-activation approval nahi")
        return (not reasons), reasons


@dataclass
class RiskConfig:
    """Configurable risk settings (Owner dashboard controls these).

    Defaults = 13 Dec 15:20 IST order: risk 7%, profit target 4%.
    Older model was risk 4% / objective 7% — set risk_pct=4.0,
    profit_target_pct=7.0 to restore it. Neither number is a promise.
    """
    risk_pct: float = 7.0               # per-trade risk budget (% balance)
    profit_target_pct: float = 4.0      # target setting only, no guarantee
    max_exposure_pct: float = 25.0      # total open exposure cap
    max_daily_loss_pct: float = 8.0     # day band iske baad
    max_drawdown_pct: float = 20.0      # peak se itna gira to band
    max_trades_per_day: int = 4
    require_stop_loss: bool = True

    def validate(self) -> list[str]:
        errs = []
        for name in ("risk_pct", "profit_target_pct", "max_exposure_pct",
                     "max_daily_loss_pct", "max_drawdown_pct"):
            v = getattr(self, name)
            if not (0 < v <= 100):
                errs.append(f"{name} 0-100 ke beech hona chahiye: {v}")
        if self.max_trades_per_day < 1:
            errs.append("max_trades_per_day kam se kam 1")
        return errs

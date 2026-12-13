"""Kabir — Central Finance & Settlement.

ChatGPT Step 106 (nauva module, 12 Dec 2026 Blackboard).

Niyam jo code mein bandhe hain:
  * KGF, HUB, BOT teenon ke hisaab BILKUL ALAG — ek project ka
    payment, kharcha, commission ya settlement doosre project mein
    jud hi nahi sakta (mix BLOCK).
  * Income sirf payment_ledger ki VERIFIED entry se. Pending /
    failed / review payment income nahi hai. (Poora refund ho chuka
    payment pehle verified tha, isliye kul bikri mein aata hai aur
    refund alag line mein kat-ta hai.)
  * TEEN ALAG NUMBER, kabhi ek nahi:
      - kul_bikri (gross sales)  = verified payment ka yog
      - bank_mein_aaya           = matched settlement se bank credit
      - asal_munafa (profit)     = project ke niyam se, neeche dekho
    Bank mein aaya paisa munafa nahi hai, kul bikri bhi munafa
    nahi hai — teeno report mein alag-alag line hain.
  * Asal munafa project-wise:
      - KGF: net bikri (bikri - refund) - kharcha
      - BOT: net bikri - affiliate commission - kharcha
      - HUB: platform commission - partner commission - kharcha
        (Hub ki kul bikri ka bada hissa vendor ka hai, woh munafa
        nahi; vendor hissa alag payable line hai.)
  * Hub commission slab bandha hai: Grocery/Water 10%,
    Home/Laundry/Repair 15%, Wedding/Corporate/Events 20%,
    Special up to 25% (rate saaf dena hoga, 25 se zyada BLOCK).
    Fixed slab se alag rate BLOCK.
  * Hub partner 25% sirf 31 Jan 2027 tak, sirf safal paid
    (VERIFIED) conversion par. Uske baad auto nahi — BLOCK,
    owner ki nayi manzoori lagegi. Unpaid enquiry/registration par
    commission zero, yahan record hi nahi banta.
  * Bot affiliate Hub partner se bilkul alag function/record hai;
    Hub payment par Bot affiliate aur Bot payment par Hub
    partner/commission — dono mix BLOCK.
  * Refund par commission/vendor/partner/affiliate hissa usi
    anupaat mein ulta (reversal) gina jaata hai — poora refund to
    commission net zero.
  * Settlement: gateway se bank tak ka milaan sirf hisaab khaaka
    hai. Expected = verified payment - refund; bank credit =
    gateway - fee hona chahiye. Mismatch par REVIEW, bank wala
    number tab tak nahi gina jaata. Duplicate settlement id ya
    ek payment ka doosra settlement BLOCK.
  * Roz ka hisaab report project-wise aur currency-wise alag;
    jis din kuch nahi, wahan saaf zero.

Koi asal paisa transfer nahi, koi network nahi, koi secret nahi,
LIVE isse nahi khulta. Standard library only. Ye in-memory
khaaka hai; asal database/server/gateway phase alag hai.
"""
from __future__ import annotations

import time
from dataclasses import dataclass, field
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from typing import Optional
from zoneinfo import ZoneInfo

try:  # package ke andar se bhi, seedha file se bhi chal sake
    from .core import ALLOW, BLOCK, WAIT, Decision
    from .country_access import BOT, HUB, KGF, PRODUCTS
    from .payment_ledger import REFUNDED, VERIFIED
except ImportError:  # pragma: no cover
    from core import ALLOW, BLOCK, WAIT, Decision
    from country_access import BOT, HUB, KGF, PRODUCTS
    from payment_ledger import REFUNDED, VERIFIED

IST = ZoneInfo("Asia/Kolkata")
ZERO = Decimal("0.00")

# Hub commission slab (percent). Special = up to 25, rate dena hoga.
HUB_COMMISSION_SLAB = {
    "grocery": Decimal("10"),
    "water": Decimal("10"),
    "home": Decimal("15"),
    "laundry": Decimal("15"),
    "repair": Decimal("15"),
    "wedding": Decimal("20"),
    "corporate": Decimal("20"),
    "events": Decimal("20"),
    "special": None,          # up to 25, explicit rate lazmi
}
HUB_SPECIAL_MAX = Decimal("25")
HUB_PARTNER_RATE = Decimal("25")                 # percent
HUB_PARTNER_LAST_DAY = date(2027, 1, 31)         # iske baad auto nahi

# Commission record ki kism — teenon kabhi mix nahi.
HUB_PLATFORM = "hub_platform"
HUB_PARTNER = "hub_partner"
BOT_AFFILIATE = "bot_affiliate"

SETTLEMENT_MATCHED = "matched"
SETTLEMENT_REVIEW = "review"


def _money(value, *, allow_zero: bool = False) -> Optional[Decimal]:
    try:
        amount = Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError):
        return None
    if amount < 0 or (amount == 0 and not allow_zero):
        return None
    return amount.quantize(Decimal("0.01"))


def _percent(value) -> Optional[Decimal]:
    try:
        rate = Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError):
        return None
    if rate <= 0 or rate > 100:
        return None
    return rate


def _day_of(now: float) -> date:
    return datetime.fromtimestamp(now, IST).date()


def _parse_day(day) -> Optional[date]:
    if day is None:
        return None
    if isinstance(day, datetime):
        return day.astimezone(IST).date()
    if isinstance(day, date):
        return day
    try:
        return date.fromisoformat(str(day).strip())
    except ValueError:
        return None


@dataclass
class ExpenseRecord:
    expense_id: str
    project: str
    amount: Decimal
    currency: str
    category: str
    note: str = ""
    created_at: float = 0.0

    def public(self) -> dict:
        return {"expense_id": self.expense_id, "project": self.project,
                "amount": float(self.amount), "currency": self.currency,
                "category": self.category, "note": self.note,
                "created_at": self.created_at}


@dataclass
class CommissionRecord:
    record_id: str
    kind: str                  # hub_platform | hub_partner | bot_affiliate
    project: str
    payment_id: str
    beneficiary_id: str        # vendor / partner / affiliate
    category: str              # hub slab category, warna ""
    rate_percent: Decimal
    amount: Decimal            # commission rakam (refund reversal alag)
    vendor_share: Decimal      # sirf hub_platform par, warna 0
    currency: str
    created_at: float = 0.0

    def public(self) -> dict:
        return {"record_id": self.record_id, "kind": self.kind,
                "project": self.project, "payment_id": self.payment_id,
                "beneficiary_id": self.beneficiary_id,
                "category": self.category,
                "rate_percent": float(self.rate_percent),
                "amount": float(self.amount),
                "vendor_share": float(self.vendor_share),
                "currency": self.currency, "created_at": self.created_at}


@dataclass
class SettlementRecord:
    settlement_id: str
    project: str
    payment_ids: list
    currency: str
    expected_amount: Decimal   # verified - refund
    gateway_amount: Decimal
    fee_amount: Decimal
    bank_amount: Decimal
    status: str                # matched | review
    reasons: list = field(default_factory=list)
    created_at: float = 0.0
    updated_at: float = 0.0

    def public(self) -> dict:
        return {"settlement_id": self.settlement_id,
                "project": self.project,
                "payment_ids": list(self.payment_ids),
                "currency": self.currency,
                "expected_amount": float(self.expected_amount),
                "gateway_amount": float(self.gateway_amount),
                "fee_amount": float(self.fee_amount),
                "bank_amount": float(self.bank_amount),
                "status": self.status, "reasons": list(self.reasons),
                "created_at": self.created_at,
                "updated_at": self.updated_at}


class FinanceService:
    """Teen project, ek finance desk, hisaab alag-alag.

    Income ka ek hi saboot payment_ledger hai — yahan koi payment
    banta nahi, sirf ledger ki VERIFIED entry padhi jaati hai.
    """

    def __init__(self, ledger) -> None:
        self.ledger = ledger
        self._expenses: dict[str, ExpenseRecord] = {}
        self._commissions: dict[str, CommissionRecord] = {}
        self._settlements: dict[str, SettlementRecord] = {}
        self._settled_payments: dict[str, str] = {}  # payment -> settlement
        self._audit: list[dict] = []
        self._seq = 0

    # -- audit ------------------------------------------------------
    def _log(self, event: str, *, project: str = "", ref: str = "",
             reason: str = "", now: Optional[float] = None) -> None:
        self._audit.append({
            "event": event, "project": project, "ref": ref,
            "reason": reason,
            "at": time.time() if now is None else now})

    def audit_log(self) -> list:
        return [dict(row) for row in self._audit]

    # -- madad ------------------------------------------------------
    def _verified_payment(self, payment_id: str, project: str):
        """Ledger se payment lo; project mel + VERIFIED lazmi.

        Poora refund ho chuka payment (status REFUNDED, kind
        payment) pehle verified tha — commission record ban sakta
        hai par net reversal ke baad zero rahega. Partner ke liye
        ye nahi chalega, wahan alag jaanch hai.
        """
        entry = self.ledger.entry(payment_id) if payment_id else None
        if entry is None or entry.kind != "payment":
            return None, Decision(BLOCK, ["payment ledger mein nahi"])
        if entry.project != project:
            return None, Decision(BLOCK, [
                f"project mix BLOCK: payment {entry.project} ka hai, "
                f"{project} mein nahi judega"])
        if entry.status not in (VERIFIED, REFUNDED):
            return None, Decision(BLOCK, [
                f"payment {entry.status} hai, verified nahi — "
                "income/commission nahi banta"])
        return entry, None

    def _net_of_refund(self, record: CommissionRecord):
        """Refund ke anupaat mein commission/vendor hissa ulta."""
        entry = self.ledger.entry(record.payment_id)
        if entry is None or entry.amount == 0:
            return ZERO, ZERO
        bacha = (entry.amount - entry.refunded_amount) / entry.amount
        commission_net = (record.amount * bacha).quantize(Decimal("0.01"))
        vendor_net = (record.vendor_share * bacha).quantize(Decimal("0.01"))
        return commission_net, vendor_net

    # -- kharcha ----------------------------------------------------
    def record_expense(self, expense_id: str, project: str, amount,
                       currency: str, category: str, *, note: str = "",
                       now: Optional[float] = None):
        now = time.time() if now is None else now
        project = (project or "").strip().upper()
        currency = (currency or "").strip().upper()
        money = _money(amount)
        if project not in PRODUCTS:
            return Decision(BLOCK, [f"unknown project {project!r}"]), None
        if not expense_id or money is None or len(currency) != 3 \
                or not (category or "").strip():
            return Decision(BLOCK, ["kharcha ke field sahi nahi"]), None
        if expense_id in self._expenses:
            self._log("duplicate_expense_blocked", project=project,
                      ref=expense_id, now=now)
            return Decision(BLOCK, ["duplicate expense id, dobara nahi"]), \
                self._expenses[expense_id]
        record = ExpenseRecord(expense_id, project, money, currency,
                               category.strip().lower(), note, now)
        self._expenses[expense_id] = record
        self._log("expense_recorded", project=project, ref=expense_id,
                  reason=f"{money} {currency} {record.category}", now=now)
        return Decision(ALLOW, [f"kharcha record, {project}"]), record

    # -- commission -------------------------------------------------
    def _add_commission(self, kind, project, entry, beneficiary_id,
                        category, rate, now):
        for old in self._commissions.values():
            if old.kind == kind and old.payment_id == entry.payment_id:
                self._log("duplicate_commission_blocked", project=project,
                          ref=entry.payment_id, reason=kind, now=now)
                return Decision(BLOCK, [
                    f"is payment par {kind} pehle se hai, duplicate BLOCK"]), old
        amount = (entry.amount * rate / Decimal("100")).quantize(
            Decimal("0.01"))
        vendor_share = (entry.amount - amount) if kind == HUB_PLATFORM \
            else ZERO
        self._seq += 1
        record = CommissionRecord(
            record_id=f"FIN-{self._seq:06d}", kind=kind, project=project,
            payment_id=entry.payment_id, beneficiary_id=beneficiary_id,
            category=category, rate_percent=rate, amount=amount,
            vendor_share=vendor_share, currency=entry.currency,
            created_at=now)
        self._commissions[record.record_id] = record
        self._log("commission_recorded", project=project,
                  ref=record.record_id,
                  reason=f"{kind} {rate}% = {amount} {entry.currency}",
                  now=now)
        return Decision(ALLOW, [f"{kind} commission record"]), record

    def record_hub_commission(self, payment_id: str, category: str,
                              vendor_id: str, *, rate_percent=None,
                              now: Optional[float] = None):
        """Hub slab commission + vendor hissa, sirf HUB payment par."""
        now = time.time() if now is None else now
        category = (category or "").strip().lower()
        if category not in HUB_COMMISSION_SLAB:
            return Decision(BLOCK, [f"unknown hub category {category!r}"]), None
        if not vendor_id:
            return Decision(BLOCK, ["vendor id lazmi hai"]), None
        slab = HUB_COMMISSION_SLAB[category]
        if slab is None:  # special, up to 25
            rate = _percent(rate_percent)
            if rate is None or rate > HUB_SPECIAL_MAX:
                return Decision(BLOCK, [
                    "special category mein rate saaf do, up to 25%"]), None
        else:
            rate = slab
            if rate_percent is not None and _percent(rate_percent) != slab:
                return Decision(BLOCK, [
                    f"{category} slab {slab}% bandha hai, "
                    f"{rate_percent}% nahi chalega"]), None
        entry, blocked = self._verified_payment(payment_id, HUB)
        if blocked is not None:
            return blocked, None
        return self._add_commission(HUB_PLATFORM, HUB, entry, vendor_id,
                                    category, rate, now)

    def record_hub_partner_commission(self, payment_id: str,
                                      partner_id: str, *,
                                      now: Optional[float] = None):
        """Hub partner 25% — sirf safal paid conversion, 31 Jan 2027 tak."""
        now = time.time() if now is None else now
        if not partner_id:
            return Decision(BLOCK, ["partner id lazmi hai"]), None
        if _day_of(now) > HUB_PARTNER_LAST_DAY:
            self._log("hub_partner_expired_blocked", project=HUB,
                      ref=payment_id,
                      reason="25% offer 31 Jan 2027 tak tha", now=now)
            return Decision(BLOCK, [
                "hub partner 25% offer 31 Jan 2027 tak tha, "
                "uske baad auto nahi — owner ki nayi manzoori lagegi"]), None
        entry, blocked = self._verified_payment(payment_id, HUB)
        if blocked is not None:
            return blocked, None
        if entry.status != VERIFIED or entry.refunded_amount >= entry.amount:
            return Decision(BLOCK, [
                "partner commission sirf safal paid conversion par, "
                "ye payment refund ho chuka hai"]), None
        return self._add_commission(HUB_PARTNER, HUB, entry, partner_id,
                                    "", HUB_PARTNER_RATE, now)

    def record_bot_affiliate_commission(self, payment_id: str,
                                        affiliate_id: str, rate_percent,
                                        *, now: Optional[float] = None):
        """Bot affiliate — Hub partner se bilkul alag, sirf BOT payment."""
        now = time.time() if now is None else now
        rate = _percent(rate_percent)
        if not affiliate_id or rate is None:
            return Decision(BLOCK, [
                "affiliate id aur sahi rate percent lazmi hai"]), None
        entry, blocked = self._verified_payment(payment_id, BOT)
        if blocked is not None:
            return blocked, None
        return self._add_commission(BOT_AFFILIATE, BOT, entry,
                                    affiliate_id, "", rate, now)

    # -- settlement -------------------------------------------------
    def _settlement_check(self, expected, gateway, fee, bank):
        reasons = []
        if gateway != expected:
            reasons.append(
                f"gateway {gateway} != expected {expected} "
                "(verified - refund)")
        if bank != gateway - fee:
            reasons.append(f"bank {bank} != gateway - fee {gateway - fee}")
        return reasons

    def record_settlement(self, settlement_id: str, project: str,
                          payment_ids, gateway_amount, bank_amount,
                          currency: str, *, fee_amount=0,
                          now: Optional[float] = None):
        """Gateway -> bank milaan. Asal transfer nahi, sirf khaaka."""
        now = time.time() if now is None else now
        project = (project or "").strip().upper()
        currency = (currency or "").strip().upper()
        gateway = _money(gateway_amount, allow_zero=True)
        bank = _money(bank_amount, allow_zero=True)
        fee = _money(fee_amount, allow_zero=True)
        ids = [str(p) for p in (payment_ids or []) if str(p).strip()]
        if project not in PRODUCTS:
            return Decision(BLOCK, [f"unknown project {project!r}"]), None
        if not settlement_id or not ids or gateway is None or bank is None \
                or fee is None or len(currency) != 3:
            return Decision(BLOCK, ["settlement ke field sahi nahi"]), None
        if len(set(ids)) != len(ids):
            return Decision(BLOCK, ["ek payment do baar settlement mein"]), None
        if settlement_id in self._settlements:
            self._log("duplicate_settlement_blocked", project=project,
                      ref=settlement_id, now=now)
            return Decision(BLOCK, ["duplicate settlement id, dobara nahi"]), \
                self._settlements[settlement_id]
        expected = ZERO
        for payment_id in ids:
            if payment_id in self._settled_payments:
                self._log("duplicate_settlement_blocked", project=project,
                          ref=payment_id,
                          reason="payment pehle settlement mein hai", now=now)
                return Decision(BLOCK, [
                    f"payment {payment_id} pehle settlement "
                    f"{self._settled_payments[payment_id]} mein hai, "
                    "duplicate BLOCK"]), None
            entry, blocked = self._verified_payment(payment_id, project)
            if blocked is not None:
                return blocked, None
            if entry.currency != currency:
                return Decision(BLOCK, [
                    f"currency mix BLOCK: payment {entry.currency}, "
                    f"settlement {currency}"]), None
            expected += entry.amount - entry.refunded_amount
        reasons = self._settlement_check(expected, gateway, fee, bank)
        status = SETTLEMENT_REVIEW if reasons else SETTLEMENT_MATCHED
        record = SettlementRecord(
            settlement_id=settlement_id, project=project, payment_ids=ids,
            currency=currency, expected_amount=expected,
            gateway_amount=gateway, fee_amount=fee, bank_amount=bank,
            status=status, reasons=reasons, created_at=now, updated_at=now)
        self._settlements[settlement_id] = record
        for payment_id in ids:
            self._settled_payments[payment_id] = settlement_id
        self._log("settlement_recorded", project=project,
                  ref=settlement_id,
                  reason=f"{status}: expected {expected}, bank {bank} "
                         f"{currency}", now=now)
        if reasons:
            return Decision(WAIT, ["settlement mismatch, review mein hai"]
                            + reasons), record
        return Decision(ALLOW, ["settlement mil gaya, bank credit bandha"]), \
            record

    def recheck_settlement(self, settlement_id: str, *, gateway_amount=None,
                           bank_amount=None, fee_amount=None,
                           now: Optional[float] = None):
        """Review wale settlement ke sudhre number dobara milaao."""
        now = time.time() if now is None else now
        record = self._settlements.get(settlement_id)
        if record is None:
            return Decision(BLOCK, ["settlement nahi mila"]), None
        if record.status == SETTLEMENT_MATCHED:
            return Decision(BLOCK, [
                "matched settlement badla nahi jaata"]), record
        gateway = record.gateway_amount if gateway_amount is None \
            else _money(gateway_amount, allow_zero=True)
        bank = record.bank_amount if bank_amount is None \
            else _money(bank_amount, allow_zero=True)
        fee = record.fee_amount if fee_amount is None \
            else _money(fee_amount, allow_zero=True)
        if gateway is None or bank is None or fee is None:
            return Decision(BLOCK, ["sudhra amount sahi nahi"]), record
        # Expected taaza rakho — beech mein refund aaya ho sakta hai.
        expected = ZERO
        for payment_id in record.payment_ids:
            entry = self.ledger.entry(payment_id)
            expected += entry.amount - entry.refunded_amount
        reasons = self._settlement_check(expected, gateway, fee, bank)
        record.expected_amount = expected
        record.gateway_amount, record.bank_amount, record.fee_amount = \
            gateway, bank, fee
        record.reasons = reasons
        record.status = SETTLEMENT_REVIEW if reasons else SETTLEMENT_MATCHED
        record.updated_at = now
        self._log("settlement_rechecked", project=record.project,
                  ref=settlement_id, reason=record.status, now=now)
        if reasons:
            return Decision(WAIT, ["abhi bhi mismatch, review mein hai"]
                            + reasons), record
        return Decision(ALLOW, ["settlement ab mil gaya"]), record

    # -- report -----------------------------------------------------
    def _project_numbers(self, project: str, day: Optional[date]) -> dict:
        """Ek project, currency-wise. Teen number alag-alag."""
        def on_day(ts):
            return day is None or _day_of(ts) == day

        buckets: dict[str, dict] = {}

        def bucket(currency):
            return buckets.setdefault(currency, {
                "kul_bikri": ZERO, "refund": ZERO, "kharcha": ZERO,
                "hub_platform_commission": ZERO, "vendor_hissa": ZERO,
                "hub_partner_commission": ZERO,
                "bot_affiliate_commission": ZERO,
                "bank_mein_aaya": ZERO, "settlement_review": 0,
                "verified_payment_count": 0})

        for row in self.ledger.entries(project):
            if not on_day(row["created_at"]):
                continue
            if row["kind"] == "payment" and row["status"] in (
                    VERIFIED, REFUNDED):
                b = bucket(row["currency"])
                b["kul_bikri"] += Decimal(str(row["amount"]))
                b["verified_payment_count"] += 1
            elif row["kind"] == "refund":
                bucket(row["currency"])["refund"] += \
                    Decimal(str(row["amount"]))
        for expense in self._expenses.values():
            if expense.project == project and on_day(expense.created_at):
                bucket(expense.currency)["kharcha"] += expense.amount
        for record in self._commissions.values():
            if record.project != project or not on_day(record.created_at):
                continue
            commission_net, vendor_net = self._net_of_refund(record)
            b = bucket(record.currency)
            if record.kind == HUB_PLATFORM:
                b["hub_platform_commission"] += commission_net
                b["vendor_hissa"] += vendor_net
            elif record.kind == HUB_PARTNER:
                b["hub_partner_commission"] += commission_net
            elif record.kind == BOT_AFFILIATE:
                b["bot_affiliate_commission"] += commission_net
        for settlement in self._settlements.values():
            if settlement.project != project \
                    or not on_day(settlement.created_at):
                continue
            b = bucket(settlement.currency)
            if settlement.status == SETTLEMENT_MATCHED:
                b["bank_mein_aaya"] += settlement.bank_amount
            else:
                b["settlement_review"] += 1

        out = {}
        for currency, b in sorted(buckets.items()):
            net_bikri = b["kul_bikri"] - b["refund"]
            if project == HUB:
                munafa = b["hub_platform_commission"] \
                    - b["hub_partner_commission"] - b["kharcha"]
            elif project == BOT:
                munafa = net_bikri - b["bot_affiliate_commission"] \
                    - b["kharcha"]
            else:  # KGF
                munafa = net_bikri - b["kharcha"]
            out[currency] = {
                # teen alag number — ek doosre ka badal kabhi nahi
                "kul_bikri": float(b["kul_bikri"]),
                "bank_mein_aaya": float(b["bank_mein_aaya"]),
                "asal_munafa": float(munafa),
                "refund": float(b["refund"]),
                "net_bikri": float(net_bikri),
                "kharcha": float(b["kharcha"]),
                "hub_platform_commission":
                    float(b["hub_platform_commission"]),
                "vendor_hissa_payable": float(b["vendor_hissa"]),
                "hub_partner_commission":
                    float(b["hub_partner_commission"]),
                "bot_affiliate_commission":
                    float(b["bot_affiliate_commission"]),
                "settlement_review_count": b["settlement_review"],
                "verified_payment_count": b["verified_payment_count"],
            }
        return out

    def daily_report(self, day=None, *, now: Optional[float] = None) -> dict:
        """Roz ka hisaab: project-wise, currency-wise, zero hai to zero.

        ``day`` "YYYY-MM-DD" / date / None (aaj, IST). Teenon project
        hamesha alag hisse mein; jis project mein us din kuch nahi,
        uski currency suchi khali aur activity_count zero hai.
        """
        if day is None:
            day = _day_of(time.time() if now is None else now)
        else:
            parsed = _parse_day(day)
            if parsed is None:
                return {"error": f"galat din {day!r}, YYYY-MM-DD do"}
            day = parsed
        projects = {}
        for project in PRODUCTS:
            currencies = self._project_numbers(project, day)
            projects[project] = {
                "currencies": currencies,
                "activity_count": sum(
                    c["verified_payment_count"] for c in currencies.values()),
            }
        return {"date": day.isoformat(), "timezone": "Asia/Kolkata",
                "projects": projects}

    def project_summary(self, project: str) -> dict:
        """Ek project ka kul (saare din) hisaab, currency-wise."""
        project = (project or "").strip().upper()
        if project not in PRODUCTS:
            return {"error": f"unknown project {project!r}"}
        return {"project": project,
                "currencies": self._project_numbers(project, None)}

    def summary(self) -> dict:
        """Teenon project alag-alag, kul hisaab. Kabhi ek yog nahi."""
        return {project: self._project_numbers(project, None)
                for project in PRODUCTS}

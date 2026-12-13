"""Kabir — Central Order + Booking + Subscription Entitlement.

ChatGPT Step 103 (chhatha module, 12 Dec 2026 Blackboard).

Niyam jo code mein bandhe hain:
  * KGF, HUB, BOT teenon ke workflow ALAG hain:
      KGF (education access): CONFIRMED -> COMPLETED, vendor assign nahi.
      HUB (service booking):  CONFIRMED -> ASSIGNED -> IN_PROGRESS
                              -> COMPLETED.
      BOT (subscription):     CONFIRMED -> IN_PROGRESS -> COMPLETED,
                              vendor assign nahi.
  * Order states: NEW, PAYMENT_PENDING, PAYMENT_REVIEW, CONFIRMED,
    ASSIGNED, IN_PROGRESS, COMPLETED, CANCELLED, REFUND_PENDING,
    REFUNDED. Galat state badlav BLOCK hai, state waisa ka waisa
    rehta hai. CANCELLED aur REFUNDED aakhiri (terminal) hain.
  * CONFIRMED sirf payment_ledger ki VERIFIED entry se banta hai —
    wahi order, wahi project, wahi amount/currency. Request body ka
    ``verified=True`` jaan-boojh kar nazarandaaz hai. Generic
    transition se CONFIRMED/REFUNDED kabhi nahi banta.
  * BOT+India order BLOCK (country gate lazmi), unknown country
    BLOCK, client_claim source BLOCK. KGF/HUB India pehle jaisa
    ALLOW. Default gate par Bot kahin ALLOW nahi; mock permitted
    desh sirf test mein.
  * Entitlement (subscription/access) sirf CONFIRMED order + abhi
    bhi VERIFIED (bina refund wali) ledger entry se milta hai.
    Expiry (valid_until) ke baad access band, refund shuru
    (REFUND_PENDING) ya ledger mein refund record hote hi band.
  * Duplicate order id idempotent hai: wahi detail phir aaye to
    purana order hi jawab hai, nayi entry nahi; alag detail ke
    saath aaye to conflict BLOCK, purana order badalta nahi.
  * Audit record har badlav (aur har blocked koshish) ka banta hai,
    secret/signature bina — secret is module mein aata hi nahi.

Koi network nahi, koi asal payment nahi, LIVE isse nahi khulta.
Standard library only. Ye in-memory khaaka hai; asal database/
server phase alag hai.
"""
from __future__ import annotations

import time
from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation
from typing import Optional

try:  # package ke andar se bhi, seedha file se bhi chal sake
    from .core import ALLOW, BLOCK, WAIT, Decision
    from .country_access import BOT, HUB, KGF, PAYMENT, PRODUCTS, CountryAccessGate
    from .payment_ledger import (FAILED, PENDING, REFUNDED as LEDGER_REFUNDED,
                                 REVIEW, VERIFIED, PaymentLedger)
except ImportError:  # pragma: no cover
    from core import ALLOW, BLOCK, WAIT, Decision
    from country_access import BOT, HUB, KGF, PAYMENT, PRODUCTS, CountryAccessGate
    from payment_ledger import (FAILED, PENDING, REFUNDED as LEDGER_REFUNDED,
                                REVIEW, VERIFIED, PaymentLedger)

# Order states — dason saaf, koi chhupa state nahi.
NEW = "NEW"
PAYMENT_PENDING = "PAYMENT_PENDING"
PAYMENT_REVIEW = "PAYMENT_REVIEW"
CONFIRMED = "CONFIRMED"
ASSIGNED = "ASSIGNED"
IN_PROGRESS = "IN_PROGRESS"
COMPLETED = "COMPLETED"
CANCELLED = "CANCELLED"
REFUND_PENDING = "REFUND_PENDING"
REFUNDED = "REFUNDED"
STATES = (NEW, PAYMENT_PENDING, PAYMENT_REVIEW, CONFIRMED, ASSIGNED,
          IN_PROGRESS, COMPLETED, CANCELLED, REFUND_PENDING, REFUNDED)
TERMINAL = (CANCELLED, REFUNDED)

# Teen alag workflow. CONFIRMED aur REFUNDED yahan jaan-boojh kar
# kisi ke nishane par nahi hain — woh sirf confirm_order() aur
# mark_refunded() se, ledger saboot ke saath bante hain.
_COMMON = {
    NEW: (PAYMENT_PENDING, CANCELLED),
    PAYMENT_PENDING: (PAYMENT_REVIEW, CANCELLED),
    PAYMENT_REVIEW: (PAYMENT_PENDING, CANCELLED),
    REFUND_PENDING: (),
    CANCELLED: (),
    REFUNDED: (),
}
WORKFLOWS = {
    KGF: {**_COMMON,
          CONFIRMED: (COMPLETED, REFUND_PENDING),
          ASSIGNED: (), IN_PROGRESS: (),
          COMPLETED: (REFUND_PENDING,)},
    HUB: {**_COMMON,
          CONFIRMED: (ASSIGNED, REFUND_PENDING),
          ASSIGNED: (IN_PROGRESS, REFUND_PENDING),
          IN_PROGRESS: (COMPLETED, REFUND_PENDING),
          COMPLETED: (REFUND_PENDING,)},
    BOT: {**_COMMON,
          CONFIRMED: (IN_PROGRESS, REFUND_PENDING),
          ASSIGNED: (),
          IN_PROGRESS: (COMPLETED, REFUND_PENDING),
          COMPLETED: (REFUND_PENDING,)},
}

# Entitlement kitne din default chalega (confirm par badla ja sakta
# hai). HUB booking hai, subscription nahi — 0 matlab expiry nahi,
# access order state + verified payment par bandha hai.
DEFAULT_ENTITLEMENT_DAYS = {KGF: 30, HUB: 0, BOT: 30}

# In states mein entitlement chal sakta hai (baaki sab mein band).
_ENTITLED_STATES = (CONFIRMED, ASSIGNED, IN_PROGRESS, COMPLETED)


def _money(value) -> Optional[Decimal]:
    try:
        amount = Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError):
        return None
    if amount <= 0:
        return None
    return amount.quantize(Decimal("0.01"))


@dataclass
class Order:
    order_id: str
    project: str
    amount: Decimal
    currency: str
    customer_id: str
    country: str
    country_source: str
    item_id: str = ""              # plan / service / product pehchan
    state: str = NEW
    payment_id: str = ""           # confirm karne wali ledger entry
    assignee_id: str = ""          # HUB vendor/team, baakiyon mein khali
    entitlement_days: int = 0
    confirmed_at: float = 0.0
    valid_until: float = 0.0       # 0 = expiry bandha nahi
    reasons: list = field(default_factory=list)
    created_at: float = 0.0
    updated_at: float = 0.0

    def public(self) -> dict:
        return {
            "order_id": self.order_id, "project": self.project,
            "amount": float(self.amount), "currency": self.currency,
            "customer_id": self.customer_id, "country": self.country,
            "item_id": self.item_id, "state": self.state,
            "payment_id": self.payment_id,
            "assignee_id": self.assignee_id,
            "entitlement_days": self.entitlement_days,
            "confirmed_at": self.confirmed_at,
            "valid_until": self.valid_until,
            "reasons": list(self.reasons),
            "created_at": self.created_at, "updated_at": self.updated_at,
        }


class OrderEngine:
    """Teen project, ek order desk, workflow alag-alag.

    Ledger saajha hai: order bante hi ledger mein bandh jata hai,
    taaki webhook payment usi se milaaya ja sake. Engine aur ledger
    ka country gate ek hi rehta hai (ledger wala), taaki dono ke
    faisle kabhi takraayein nahi.
    """

    def __init__(self, ledger: Optional[PaymentLedger] = None,
                 country_gate: Optional[CountryAccessGate] = None) -> None:
        self.ledger = ledger or PaymentLedger(country_gate=country_gate)
        self.country_gate = self.ledger.country_gate
        self._orders: dict[str, Order] = {}
        self._audit: list[dict] = []

    # -- audit ------------------------------------------------------
    def _log(self, event: str, order: Optional[Order] = None, *,
             order_id: str = "", project: str = "", old_state: str = "",
             new_state: str = "", reason: str = "",
             now: Optional[float] = None) -> None:
        # Secret/signature is module mein aata hi nahi.
        self._audit.append({
            "event": event,
            "order_id": order.order_id if order else order_id,
            "project": order.project if order else project,
            "old_state": old_state, "new_state": new_state,
            "reason": reason,
            "at": time.time() if now is None else now,
        })

    def audit_log(self) -> list:
        return [dict(row) for row in self._audit]

    # -- order banana ------------------------------------------------
    def create_order(self, order_id: str, project: str, amount,
                     currency: str, *, customer_id: str = "",
                     country: str = "", country_source: str = "client_claim",
                     item_id: str = "", commission_rate=0,
                     now: Optional[float] = None):
        """Order NEW state mein banta hai, ledger mein bandha hua.

        Country gate pehle: BOT+India, unknown country aur
        client_claim par order banta hi nahi. Duplicate id wahi
        detail ke saath idempotent hai, alag detail par BLOCK.
        """
        now = time.time() if now is None else now
        project = (project or "").strip().upper()
        currency = (currency or "").strip().upper()
        money = _money(amount)
        if project not in PRODUCTS:
            return Decision(BLOCK, [f"unknown project {project!r}"]), None
        if not order_id or money is None or len(currency) != 3 \
                or not customer_id:
            return Decision(BLOCK, [
                "order id / amount / currency / customer sahi nahi"]), None

        old = self._orders.get(order_id)
        if old is not None:
            same = (old.project == project and old.amount == money
                    and old.currency == currency
                    and old.customer_id == customer_id)
            self._log("duplicate_order_blocked", old,
                      old_state=old.state, new_state=old.state,
                      reason="idempotent duplicate" if same
                             else "duplicate id, alag detail conflict",
                      now=now)
            if same:
                return Decision(ALLOW, [
                    f"order {order_id} pehle se hai, wahi jawab "
                    "(idempotent)"]), old
            return Decision(BLOCK, [
                "duplicate order id alag detail ke saath, conflict "
                "BLOCK"]), old

        gate = self.country_gate.check(project, PAYMENT, country,
                                       source=country_source)
        if not gate.allowed:
            self._log("order_blocked_country", order_id=order_id,
                      project=project, reason="; ".join(gate.reasons),
                      now=now)
            return Decision(gate.status, list(gate.reasons)), None

        bound = self.ledger.register_order(
            order_id, project, money, currency, customer_id=customer_id,
            country=gate.country, country_source=country_source,
            commission_rate=commission_rate, now=now)
        if not bound.allowed:
            self._log("order_blocked_ledger", order_id=order_id,
                      project=project, reason="; ".join(bound.reasons),
                      now=now)
            return Decision(bound.status, list(bound.reasons)), None

        order = Order(order_id=order_id, project=project, amount=money,
                      currency=currency, customer_id=customer_id,
                      country=gate.country, country_source=country_source,
                      item_id=item_id, created_at=now, updated_at=now)
        self._orders[order_id] = order
        self._log("order_created", order, new_state=NEW,
                  reason=f"{money} {currency}", now=now)
        return Decision(ALLOW, [f"order {order_id} bana, {project}, NEW"]), order

    # -- state badlav -------------------------------------------------
    def _move(self, order: Order, new_state: str, reason: str,
              now: float) -> None:
        old_state = order.state
        order.state = new_state
        order.updated_at = now
        self._log("order_state_changed", order, old_state=old_state,
                  new_state=new_state, reason=reason, now=now)

    def transition(self, order_id: str, new_state: str, *,
                   assignee_id: str = "", reason: str = "",
                   now: Optional[float] = None):
        """Aam state badlav, project workflow ke hisaab se.

        CONFIRMED aur REFUNDED yahan se kabhi nahi bante — unke
        liye ledger saboot wala confirm_order()/mark_refunded() hai.
        Galat badlav BLOCK, state waisa ka waisa.
        """
        now = time.time() if now is None else now
        new_state = (new_state or "").strip().upper()
        order = self._orders.get(order_id)
        if order is None:
            return Decision(BLOCK, ["order nahi mila"]), None
        if new_state not in STATES:
            self._log("transition_blocked", order, old_state=order.state,
                      new_state=new_state, reason="unknown state", now=now)
            return Decision(BLOCK, [f"unknown state {new_state!r}"]), order
        if new_state in (CONFIRMED, REFUNDED):
            self._log("transition_blocked", order, old_state=order.state,
                      new_state=new_state,
                      reason="ledger saboot ke bina ye state nahi banta",
                      now=now)
            return Decision(BLOCK, [
                f"{new_state} sirf ledger VERIFIED/refund saboot se "
                "banta hai, generic transition se nahi"]), order
        allowed = WORKFLOWS[order.project].get(order.state, ())
        if new_state not in allowed:
            self._log("transition_blocked", order, old_state=order.state,
                      new_state=new_state,
                      reason=f"{order.project} workflow mein "
                             f"{order.state} -> {new_state} mana hai",
                      now=now)
            return Decision(BLOCK, [
                f"galat badlav: {order.project} order "
                f"{order.state} se {new_state} nahi ja sakta"]), order
        if new_state == ASSIGNED:
            if not assignee_id:
                return Decision(BLOCK, [
                    "ASSIGNED ke liye assignee (vendor/team) lazmi hai"]), order
            order.assignee_id = assignee_id
        self._move(order, new_state, reason or "transition", now)
        return Decision(ALLOW, [
            f"order {order_id} ab {new_state} hai"]), order

    def begin_payment(self, order_id: str, *, now: Optional[float] = None):
        """NEW/PAYMENT_REVIEW -> PAYMENT_PENDING (payment ka intezaar)."""
        return self.transition(order_id, PAYMENT_PENDING,
                               reason="payment shuru", now=now)

    def cancel(self, order_id: str, *, reason: str = "cancelled",
               now: Optional[float] = None):
        """Cancel sirf bina-confirm order ka; paid order refund raaste se."""
        return self.transition(order_id, CANCELLED, reason=reason, now=now)

    # -- confirm: sirf ledger VERIFIED se ------------------------------
    def confirm_order(self, order_id: str, payment_id: str, *,
                      entitlement_days: Optional[int] = None,
                      body_verified: bool = False,
                      now: Optional[float] = None):
        """Order CONFIRMED sirf ledger ki VERIFIED entry se.

        Entry wahi order/project/amount/currency ki honi chahiye.
        ``body_verified=True`` jaan-boojh kar nazarandaaz hai.
        Pending/review payment par order wahi state mein jaakar
        WAIT deta hai; failed par BLOCK, dobara koshish khuli hai.
        """
        del body_verified  # body ka daava saboot nahi hai
        now = time.time() if now is None else now
        order = self._orders.get(order_id)
        if order is None:
            return Decision(BLOCK, ["order nahi mila"]), None
        if order.state in _ENTITLED_STATES or order.state == REFUND_PENDING:
            if order.payment_id == payment_id and payment_id:
                self._log("confirm_idempotent", order,
                          old_state=order.state, new_state=order.state,
                          reason="wahi payment, dobara confirm nahi",
                          now=now)
                return Decision(ALLOW, [
                    "order pehle se confirmed hai, wahi payment "
                    "(idempotent)"]), order
            return Decision(BLOCK, [
                "order pehle se confirmed hai, doosra payment "
                "nahi lagega"]), order
        if order.state in TERMINAL:
            return Decision(BLOCK, [
                f"order {order.state} hai, confirm band"]), order
        if order.state == NEW:
            return Decision(BLOCK, [
                "pehle begin_payment karo: NEW se seedha CONFIRMED "
                "nahi hota"]), order

        # Country gate confirm par bhi dobara: bandish badli ho to rukega.
        gate = self.country_gate.check(order.project, PAYMENT,
                                       order.country,
                                       source=order.country_source)
        if not gate.allowed:
            self._log("confirm_blocked_country", order,
                      old_state=order.state,
                      reason="; ".join(gate.reasons), now=now)
            return Decision(gate.status, list(gate.reasons)), order

        entry = self.ledger.entry(payment_id)
        if entry is None or entry.kind != "payment":
            self._log("confirm_blocked", order, old_state=order.state,
                      reason="ledger entry nahi", now=now)
            return Decision(BLOCK, [
                "ledger mein payment entry nahi, confirm band"]), order
        if entry.order_id != order.order_id or entry.project != order.project \
                or entry.amount != order.amount \
                or entry.currency != order.currency:
            self._log("confirm_blocked", order, old_state=order.state,
                      reason="payment order/project/amount se mel nahi khata",
                      now=now)
            return Decision(BLOCK, [
                "payment is order ka nahi hai (order/project/amount "
                "mismatch), confirm band"]), order
        if entry.customer_id and entry.customer_id != order.customer_id:
            return Decision(BLOCK, [
                "payment doosre customer ka hai, confirm band"]), order
        if entry.status == PENDING:
            if order.state != PAYMENT_PENDING:
                self._move(order, PAYMENT_PENDING, "payment pending", now)
            return Decision(WAIT, ["payment pending hai, intezaar karo"]), order
        if entry.status == REVIEW:
            if order.state != PAYMENT_REVIEW:
                self._move(order, PAYMENT_REVIEW,
                           "payment review mein hai", now)
            return Decision(WAIT, [
                "payment review mein hai, confirm ruka hai"]), order
        if entry.status != VERIFIED:
            self._log("confirm_blocked", order, old_state=order.state,
                      reason=f"payment {entry.status} hai", now=now)
            return Decision(BLOCK, [
                f"payment {entry.status} hai, verified nahi — "
                "confirm band"]), order

        days = DEFAULT_ENTITLEMENT_DAYS[order.project] \
            if entitlement_days is None else int(entitlement_days)
        if days < 0:
            return Decision(BLOCK, ["entitlement days negative nahi"]), order
        order.payment_id = payment_id
        order.entitlement_days = days
        order.confirmed_at = now
        order.valid_until = now + days * 86400 if days else 0.0
        self._move(order, CONFIRMED,
                   f"ledger VERIFIED payment {payment_id}", now)
        return Decision(ALLOW, [
            f"order {order_id} CONFIRMED, entitlement "
            f"{days} din" if days else
            f"order {order_id} CONFIRMED"]), order

    # -- refund ---------------------------------------------------------
    def request_refund(self, order_id: str, *, reason: str = "refund manga",
                       now: Optional[float] = None):
        """CONFIRMED/.../COMPLETED -> REFUND_PENDING. Access yahin band."""
        return self.transition(order_id, REFUND_PENDING,
                               reason=reason, now=now)

    def mark_refunded(self, order_id: str, refund_id: str, *,
                      now: Optional[float] = None):
        """REFUNDED sirf ledger ki refund entry se, wahi order ki."""
        now = time.time() if now is None else now
        order = self._orders.get(order_id)
        if order is None:
            return Decision(BLOCK, ["order nahi mila"]), None
        if order.state == REFUNDED:
            return Decision(ALLOW, [
                "order pehle se REFUNDED hai (idempotent)"]), order
        if order.state != REFUND_PENDING:
            return Decision(BLOCK, [
                f"order {order.state} hai, pehle request_refund karo"]), order
        entry = self.ledger.entry(refund_id)
        if entry is None or entry.kind != "refund" \
                or entry.status != LEDGER_REFUNDED \
                or entry.order_id != order.order_id \
                or entry.linked_payment_id != order.payment_id:
            self._log("refund_blocked", order, old_state=order.state,
                      reason="ledger refund saboot nahi", now=now)
            return Decision(BLOCK, [
                "ledger mein is order ka refund record nahi, "
                "REFUNDED nahi banta"]), order
        self._move(order, REFUNDED, f"ledger refund {refund_id}", now)
        return Decision(ALLOW, [f"order {order_id} REFUNDED"]), order

    # -- entitlement / access -------------------------------------------
    def check_access(self, customer_id: str, project: str, *,
                     order_id: str = "",
                     now: Optional[float] = None) -> Decision:
        """Subscription/access sirf CONFIRMED order + VERIFIED payment se.

        Expiry ke baad band, refund (pending ya ledger record) par
        band, doosre customer/project ka order access nahi deta.
        """
        now = time.time() if now is None else now
        project = (project or "").strip().upper()
        if project not in PRODUCTS:
            return Decision(BLOCK, [f"unknown project {project!r}"])
        candidates = [self._orders[order_id]] if order_id in self._orders \
            else [o for o in self._orders.values()
                  if o.customer_id == customer_id and o.project == project]
        if order_id and order_id not in self._orders:
            return Decision(BLOCK, ["order nahi mila, access band"])
        reasons = []
        for order in candidates:
            if order.customer_id != customer_id or order.project != project:
                reasons.append("order doosre customer/project ka hai")
                continue
            if order.state not in _ENTITLED_STATES:
                reasons.append(f"order {order.state} hai, access band")
                continue
            entry = self.ledger.entry(order.payment_id)
            if entry is None or entry.status != VERIFIED \
                    or entry.refunded_amount > 0:
                reasons.append("payment verified nahi ya refund ho chuka, "
                               "access band")
                continue
            if order.valid_until and now >= order.valid_until:
                reasons.append("entitlement expiry ho gayi, access band")
                continue
            return Decision(ALLOW, [
                f"{project} access chalu hai, order {order.order_id} "
                f"({order.state})"])
        return Decision(BLOCK, reasons or [
            f"{project} ka confirmed order nahi, access band"])

    # -- padhna ----------------------------------------------------------
    def order(self, order_id: str) -> Optional[Order]:
        return self._orders.get(order_id)

    def orders(self, project: Optional[str] = None,
               customer_id: str = "") -> list:
        rows = [o.public() for o in self._orders.values()
                if (project is None or o.project == project.upper())
                and (not customer_id or o.customer_id == customer_id)]
        return sorted(rows, key=lambda r: (r["created_at"], r["order_id"]))

"""Customer Support + Complaint + Refund Dispute (Step 105).

Teen project (KGF / HUB / BOT) ke support ticket bilkul alag hain:
ticket, refund aur record project ke saath bandhe hain, ek project
ki shikayat doosre project ke record mein nahi ghulti.

Niyam jo code mein bandhe hain:
  * Ticket states: TICKET_CREATED, ACKNOWLEDGED, ASSIGNED,
    INVESTIGATING, ACTION_REQUIRED, RESOLVED, CLOSED, REOPENED.
    Galat badlav (jaise seedha CREATED -> RESOLVED ya CLOSED ->
    INVESTIGATING) BLOCK hai; state waisa ka waisa rahta hai.
  * Har ticket ki unique id, project, customer, aur jab ho to
    order/payment ka jod. Payment jod sirf ledger mein maujood
    entry se hoga aur project/customer mel khana lazmi hai —
    doosre project ka payment is ticket par nahi judega.
  * Refund sirf payment_ledger ki VERIFIED entry se juda hoga.
    Rakam asal payment ke bache hue hisse se zyada kabhi nahi,
    duplicate refund (wahi refund id, ya wahi ticket par doosra
    pending refund) BLOCK hai. Refund approve/reject sirf
    OWNER/ADMIN kar sakta hai (auth RBAC: refund.process);
    SUPPORT refund approve NAHI kar sakta — woh sirf ticket
    sambhalta hai. Approve par asal ledger refund record banta
    hai (commission reversal samet), yahan koi asal paisa nahi
    jaata, koi gateway call nahi.
  * Shikayat ka jawab sirf approved template se jaata hai
    (notifications ka {project}_support_update, transactional).
    Free-text template ka raasta nahi; jawab ke shabd mein vaada /
    guaranteed profit / tip aaye to BLOCK.
  * Samay seema record hoti hai: pehla jawab aur hal (resolution)
    ka target ticket banne par bandh jaata hai. Der ho to alert
    record banta hai (ek ticket par ek kism ka alert ek hi baar).
  * Audit: har badlav ka record — ticket, project, actor role,
    purani/nayi state, wajah, samay. Shikayat ka text, jawab ka
    text ya koi secret audit mein kabhi nahi aata.

Koi network nahi, koi asal refund/message nahi, LIVE isse nahi
khulta. Standard library only. Ye in-memory khaaka hai; asal
database/server/channel phase alag hai.
"""
from __future__ import annotations

import time
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from typing import Optional

try:  # package ke andar se bhi, seedha file se bhi chal sake
    from .core import ALLOW, BLOCK, Decision
    from .country_access import PRODUCTS
    from .auth import (ADMIN, CUSTOMER, OWNER, P_CUSTOMER_SUPPORT,
                       P_REFUND_PROCESS, AuthService)
    from .notifications import NotificationService, banned_phrase
    from .payment_ledger import VERIFIED, PaymentLedger
except ImportError:  # pragma: no cover
    from core import ALLOW, BLOCK, Decision
    from country_access import PRODUCTS
    from auth import (ADMIN, CUSTOMER, OWNER, P_CUSTOMER_SUPPORT,
                      P_REFUND_PROCESS, AuthService)
    from notifications import NotificationService, banned_phrase
    from payment_ledger import VERIFIED, PaymentLedger

# Ticket states — yahi aath, iske bahar kuch nahi.
TICKET_CREATED = "TICKET_CREATED"
ACKNOWLEDGED = "ACKNOWLEDGED"
ASSIGNED = "ASSIGNED"
INVESTIGATING = "INVESTIGATING"
ACTION_REQUIRED = "ACTION_REQUIRED"
RESOLVED = "RESOLVED"
CLOSED = "CLOSED"
REOPENED = "REOPENED"
STATES = (TICKET_CREATED, ACKNOWLEDGED, ASSIGNED, INVESTIGATING,
          ACTION_REQUIRED, RESOLVED, CLOSED, REOPENED)

# Kaunsi state se kahan ja sakte hain. Jo yahan nahi, woh BLOCK.
TRANSITIONS = {
    TICKET_CREATED: (ACKNOWLEDGED, ASSIGNED),
    ACKNOWLEDGED: (ASSIGNED,),
    ASSIGNED: (INVESTIGATING,),
    INVESTIGATING: (ACTION_REQUIRED, RESOLVED),
    ACTION_REQUIRED: (INVESTIGATING, RESOLVED),
    RESOLVED: (CLOSED, REOPENED),
    CLOSED: (REOPENED,),
    REOPENED: (ACKNOWLEDGED, ASSIGNED, INVESTIGATING),
}

CATEGORIES = ("general", "payment", "refund", "access", "service", "other")

# Refund request states.
REFUND_REQUESTED = "REQUESTED"
REFUND_APPROVED = "APPROVED"
REFUND_REJECTED = "REJECTED"

# Samay seema (ghante): pehla jawab 4 ghante, hal 72 ghante.
FIRST_RESPONSE_HOURS = 4
RESOLUTION_HOURS = 72


def _money(value) -> Optional[Decimal]:
    try:
        amount = Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError):
        return None
    if amount <= 0:
        return None
    return amount.quantize(Decimal("0.01"))


@dataclass
class Ticket:
    ticket_id: str
    project: str
    customer_id: str
    customer_name: str
    subject: str
    category: str
    description: str = ""
    order_id: str = ""
    payment_id: str = ""
    state: str = TICKET_CREATED
    assignee_id: str = ""
    created_at: float = 0.0
    updated_at: float = 0.0
    first_response_target: float = 0.0
    resolution_target: float = 0.0
    first_response_at: float = 0.0
    resolved_at: float = 0.0
    reopened_count: int = 0

    def public(self) -> dict:
        # Description yahan bhi nahi — woh customer ka apna text hai,
        # report/audit mein ghumana nahi hai.
        return {
            "ticket_id": self.ticket_id, "project": self.project,
            "customer_id": self.customer_id,
            "customer_name": self.customer_name,
            "subject": self.subject, "category": self.category,
            "order_id": self.order_id, "payment_id": self.payment_id,
            "state": self.state, "assignee_id": self.assignee_id,
            "created_at": self.created_at, "updated_at": self.updated_at,
            "first_response_target": self.first_response_target,
            "resolution_target": self.resolution_target,
            "first_response_at": self.first_response_at,
            "resolved_at": self.resolved_at,
            "reopened_count": self.reopened_count,
        }


@dataclass
class RefundRequest:
    refund_id: str
    ticket_id: str
    project: str
    payment_id: str
    order_id: str
    amount: Decimal
    currency: str
    status: str = REFUND_REQUESTED
    requested_by_role: str = ""
    decided_by_role: str = ""
    ledger_refund_id: str = ""
    created_at: float = 0.0
    decided_at: float = 0.0

    def public(self) -> dict:
        return {
            "refund_id": self.refund_id, "ticket_id": self.ticket_id,
            "project": self.project, "payment_id": self.payment_id,
            "order_id": self.order_id, "amount": float(self.amount),
            "currency": self.currency, "status": self.status,
            "requested_by_role": self.requested_by_role,
            "decided_by_role": self.decided_by_role,
            "ledger_refund_id": self.ledger_refund_id,
            "created_at": self.created_at, "decided_at": self.decided_at,
        }


class SupportService:
    """Teen project, ek support desk, ticket/refund alag-alag."""

    def __init__(self, ledger: Optional[PaymentLedger] = None,
                 notifications: Optional[NotificationService] = None,
                 auth: Optional[AuthService] = None,
                 first_response_hours: float = FIRST_RESPONSE_HOURS,
                 resolution_hours: float = RESOLUTION_HOURS) -> None:
        self.ledger = ledger if ledger is not None else PaymentLedger()
        self.notifications = (notifications if notifications is not None
                              else NotificationService())
        self.auth = auth if auth is not None else AuthService()
        self.first_response_seconds = float(first_response_hours) * 3600
        self.resolution_seconds = float(resolution_hours) * 3600
        self._tickets: dict[str, Ticket] = {}
        self._refunds: dict[str, RefundRequest] = {}
        self._alerts: list[dict] = []
        self._alert_keys: set = set()
        self._audit: list[dict] = []
        self._seq = 0
        self._refund_seq = 0

    # -- audit ------------------------------------------------------
    def _log(self, event: str, *, ticket: Optional[Ticket] = None,
             ticket_id: str = "", project: str = "", actor_role: str = "",
             old_state: str = "", new_state: str = "", reason: str = "",
             now: Optional[float] = None) -> None:
        # Shikayat/jawab ka text ya secret yahan kabhi nahi aata.
        self._audit.append({
            "event": event,
            "ticket_id": ticket.ticket_id if ticket else ticket_id,
            "project": ticket.project if ticket else project,
            "actor_role": (actor_role or "").strip().upper(),
            "old_state": old_state, "new_state": new_state,
            "reason": reason,
            "at": time.time() if now is None else now,
        })

    def audit_log(self) -> list:
        return [dict(row) for row in self._audit]

    # -- ticket banana ------------------------------------------------
    def create_ticket(self, project: str, customer_id: str, subject: str,
                      *, customer_name: str = "", category: str = "general",
                      description: str = "", order_id: str = "",
                      payment_id: str = "",
                      now: Optional[float] = None):
        """Naya ticket. Payment jod diya hai to ledger entry maujood
        hona aur project/customer/order mel khana lazmi hai."""
        now = time.time() if now is None else now
        project = (project or "").strip().upper()
        category = (category or "general").strip().lower()
        if project not in PRODUCTS:
            return Decision(BLOCK, [f"unknown project {project!r}"]), None
        if not customer_id or not (subject or "").strip():
            return Decision(BLOCK, ["customer / subject sahi nahi"]), None
        if category not in CATEGORIES:
            return Decision(BLOCK, [f"unknown category {category!r}"]), None
        if payment_id:
            entry = self.ledger.entry(payment_id)
            if entry is None or entry.kind != "payment":
                self._log("ticket_blocked_payment", project=project,
                          reason="payment ledger mein nahi", now=now)
                return Decision(BLOCK, [
                    "payment ledger mein nahi, jod band"]), None
            if entry.project != project:
                self._log("ticket_blocked_payment", project=project,
                          reason=f"payment {entry.project} ka hai", now=now)
                return Decision(BLOCK, [
                    f"payment {entry.project} ka hai, {project} ticket "
                    "par nahi judega (project alag)"]), None
            if entry.customer_id and entry.customer_id != customer_id:
                return Decision(BLOCK, [
                    "payment doosre customer ka hai, jod band"]), None
            if order_id and entry.order_id != order_id:
                return Decision(BLOCK, [
                    "order payment se mel nahi khata, jod band"]), None
            order_id = order_id or entry.order_id
        self._seq += 1
        ticket = Ticket(
            ticket_id=f"SUP-{project}-{self._seq:06d}", project=project,
            customer_id=customer_id,
            customer_name=customer_name or customer_id,
            subject=subject.strip(), category=category,
            description=description or "", order_id=order_id or "",
            payment_id=payment_id or "", created_at=now, updated_at=now,
            first_response_target=now + self.first_response_seconds,
            resolution_target=now + self.resolution_seconds)
        self._tickets[ticket.ticket_id] = ticket
        self._log("ticket_created", ticket=ticket, new_state=TICKET_CREATED,
                  reason=f"category {category}", now=now)
        return Decision(ALLOW, [f"ticket {ticket.ticket_id} bana"]), ticket

    # -- state badlav ---------------------------------------------------
    def _staff_allowed(self, actor_role: str) -> bool:
        return self.auth.authorize(actor_role, P_CUSTOMER_SUPPORT).allowed

    def transition(self, ticket_id: str, to_state: str, *,
                   actor_role: str, actor_id: str = "",
                   now: Optional[float] = None) -> Decision:
        """State badlo, sirf allowed raaste se. Ticket ka kaam staff
        (OWNER/ADMIN/SUPPORT) karta hai; customer sirf apna ticket
        REOPEN kar sakta hai. Galat badlav BLOCK, state nahi badalti."""
        now = time.time() if now is None else now
        ticket = self._tickets.get(ticket_id)
        if ticket is None:
            return Decision(BLOCK, ["ticket nahi mila"])
        to_state = (to_state or "").strip().upper()
        actor_role = (actor_role or "").strip().upper()
        if to_state not in STATES:
            return Decision(BLOCK, [f"unknown state {to_state!r}"])
        if actor_role == CUSTOMER:
            if to_state != REOPENED or actor_id != ticket.customer_id:
                self._log("transition_blocked", ticket=ticket,
                          actor_role=actor_role, old_state=ticket.state,
                          new_state=to_state,
                          reason="customer sirf apna ticket reopen "
                                 "kar sakta hai", now=now)
                return Decision(BLOCK, [
                    "customer sirf apna ticket reopen kar sakta hai"])
        elif not self._staff_allowed(actor_role):
            self._log("transition_blocked", ticket=ticket,
                      actor_role=actor_role, old_state=ticket.state,
                      new_state=to_state,
                      reason="is role ko support kaam allowed nahi", now=now)
            return Decision(BLOCK, [
                f"{actor_role or 'unknown'} ko support ticket ka kaam "
                "allowed NAHI hai"])
        if to_state not in TRANSITIONS[ticket.state]:
            self._log("transition_blocked", ticket=ticket,
                      actor_role=actor_role, old_state=ticket.state,
                      new_state=to_state, reason="galat state badlav",
                      now=now)
            return Decision(BLOCK, [
                f"{ticket.state} se {to_state} jaana band hai"])
        old = ticket.state
        ticket.state = to_state
        ticket.updated_at = now
        if to_state == ACKNOWLEDGED and not ticket.first_response_at:
            ticket.first_response_at = now
        if to_state == RESOLVED:
            ticket.resolved_at = now
        if to_state == REOPENED:
            ticket.reopened_count += 1
            ticket.resolved_at = 0.0
            # Hal ka naya target reopen se bandhta hai.
            ticket.resolution_target = now + self.resolution_seconds
        self._log("ticket_transition", ticket=ticket, actor_role=actor_role,
                  old_state=old, new_state=to_state, now=now)
        return Decision(ALLOW, [f"ticket {old} -> {to_state}"])

    def assign(self, ticket_id: str, assignee_id: str, *,
               actor_role: str, now: Optional[float] = None) -> Decision:
        """Ticket kisi staff ko do. CREATED/ACK/REOPENED se ASSIGNED
        state mein jayega; aage badhe ticket par sirf assignee badlega."""
        now = time.time() if now is None else now
        ticket = self._tickets.get(ticket_id)
        if ticket is None:
            return Decision(BLOCK, ["ticket nahi mila"])
        if not assignee_id:
            return Decision(BLOCK, ["assignee sahi nahi"])
        if not self._staff_allowed(actor_role):
            return Decision(BLOCK, [
                f"{(actor_role or 'unknown').upper()} ko support ticket "
                "ka kaam allowed NAHI hai"])
        if ticket.state in (RESOLVED, CLOSED):
            return Decision(BLOCK, [
                f"{ticket.state} ticket assign nahi hoga, pehle reopen"])
        old = ticket.state
        ticket.assignee_id = assignee_id
        if ASSIGNED in TRANSITIONS[ticket.state]:
            ticket.state = ASSIGNED
        ticket.updated_at = now
        self._log("ticket_assigned", ticket=ticket, actor_role=actor_role,
                  old_state=old, new_state=ticket.state,
                  reason=f"assignee {assignee_id}", now=now)
        return Decision(ALLOW, [f"ticket {assignee_id} ko diya gaya"])

    # -- jawab (approved template) --------------------------------------
    def reply(self, ticket_id: str, update: str, *, actor_role: str,
              now: Optional[float] = None):
        """Customer ko jawab sirf approved support template se queue
        hoga (asal bhejna nahi). Vaada/tip wala shabd BLOCK."""
        now = time.time() if now is None else now
        ticket = self._tickets.get(ticket_id)
        if ticket is None:
            return Decision(BLOCK, ["ticket nahi mila"]), None
        if not self._staff_allowed(actor_role):
            return Decision(BLOCK, [
                f"{(actor_role or 'unknown').upper()} ko support jawab "
                "allowed NAHI hai"]), None
        if ticket.state in (RESOLVED, CLOSED):
            return Decision(BLOCK, [
                f"{ticket.state} ticket par jawab band, pehle reopen"]), None
        if not (update or "").strip():
            return Decision(BLOCK, ["jawab khali hai"]), None
        bad = banned_phrase(update)
        if bad:
            self._log("reply_blocked", ticket=ticket, actor_role=actor_role,
                      reason=f"vaada/tip wala shabd {bad!r}", now=now)
            return Decision(BLOCK, [
                f"jawab mein vaada/tip wala shabd {bad!r}, BLOCK"]), None
        template_id = f"{ticket.project.lower()}_support_update"
        decision, record = self.notifications.queue_message(
            ticket.customer_id, ticket.project, template_id,
            {"name": ticket.customer_name, "ticket_id": ticket.ticket_id,
             "update": update.strip()},
            enquiry_id=ticket.ticket_id, now=now)
        if not decision.allowed:
            self._log("reply_blocked", ticket=ticket, actor_role=actor_role,
                      reason="; ".join(decision.reasons), now=now)
            return decision, record
        if not ticket.first_response_at:
            ticket.first_response_at = now
        ticket.updated_at = now
        self._log("ticket_reply_queued", ticket=ticket,
                  actor_role=actor_role, old_state=ticket.state,
                  new_state=ticket.state,
                  reason=f"template {template_id} queued", now=now)
        return Decision(ALLOW, ["jawab approved template se queue hua"]), record

    # -- refund ---------------------------------------------------------
    def request_refund(self, ticket_id: str, amount, *, actor_role: str,
                       refund_id: str = "",
                       now: Optional[float] = None):
        """Refund maango. Sirf ticket se jude VERIFIED payment par,
        rakam bache hue hisse se zyada nahi, duplicate BLOCK.
        Maangna staff ka kaam hai; approve alag, sirf OWNER/ADMIN."""
        now = time.time() if now is None else now
        ticket = self._tickets.get(ticket_id)
        if ticket is None:
            return Decision(BLOCK, ["ticket nahi mila"]), None
        if not self._staff_allowed(actor_role):
            return Decision(BLOCK, [
                f"{(actor_role or 'unknown').upper()} ko refund maangna "
                "allowed NAHI hai"]), None
        money = _money(amount)
        if money is None:
            return Decision(BLOCK, ["refund rakam sahi nahi"]), None
        if not ticket.payment_id:
            self._log("refund_blocked", ticket=ticket, actor_role=actor_role,
                      reason="ticket par payment jod nahi", now=now)
            return Decision(BLOCK, [
                "ticket par payment jod nahi, refund band"]), None
        entry = self.ledger.entry(ticket.payment_id)
        if entry is None or entry.kind != "payment":
            return Decision(BLOCK, ["asal payment ledger mein nahi"]), None
        if entry.project != ticket.project:
            return Decision(BLOCK, [
                "payment doosre project ka hai, refund band"]), None
        if entry.status != VERIFIED:
            self._log("refund_blocked", ticket=ticket, actor_role=actor_role,
                      reason=f"payment {entry.status} hai", now=now)
            return Decision(BLOCK, [
                f"refund sirf VERIFIED payment par, ye {entry.status} "
                "hai"]), None
        bacha = entry.amount - entry.refunded_amount
        if money > bacha:
            self._log("refund_blocked", ticket=ticket, actor_role=actor_role,
                      reason=f"rakam bache {bacha} se zyada", now=now)
            return Decision(BLOCK, [
                f"refund rakam asal payment ke bache hue {bacha} "
                f"{entry.currency} se zyada hai"]), None
        if refund_id and refund_id in self._refunds:
            self._log("refund_blocked", ticket=ticket, actor_role=actor_role,
                      reason="duplicate refund id", now=now)
            return Decision(BLOCK, [
                "duplicate refund id, dobara nahi"]), self._refunds[refund_id]
        for old in self._refunds.values():
            if (old.ticket_id == ticket_id
                    and old.status == REFUND_REQUESTED):
                self._log("refund_blocked", ticket=ticket,
                          actor_role=actor_role,
                          reason="is ticket par refund pehle se pending",
                          now=now)
                return Decision(BLOCK, [
                    "is ticket par ek refund pehle se pending hai, "
                    "duplicate BLOCK"]), old
        if not refund_id:
            self._refund_seq += 1
            refund_id = f"REF-{ticket.project}-{self._refund_seq:06d}"
        refund = RefundRequest(
            refund_id=refund_id, ticket_id=ticket_id, project=ticket.project,
            payment_id=ticket.payment_id, order_id=entry.order_id,
            amount=money, currency=entry.currency,
            requested_by_role=(actor_role or "").strip().upper(),
            created_at=now)
        self._refunds[refund_id] = refund
        self._log("refund_requested", ticket=ticket, actor_role=actor_role,
                  reason=f"refund {refund_id} {money} {entry.currency} "
                         f"payment {ticket.payment_id} par", now=now)
        return Decision(ALLOW, [f"refund {refund_id} maanga gaya"]), refund

    def _decide_refund(self, refund_id: str, actor_role: str, approve: bool,
                       now: Optional[float]):
        now = time.time() if now is None else now
        refund = self._refunds.get(refund_id)
        if refund is None:
            return Decision(BLOCK, ["refund nahi mila"]), None
        ticket = self._tickets.get(refund.ticket_id)
        # RBAC: refund.process sirf OWNER/ADMIN ke paas hai.
        # SUPPORT ke paas ye permission hi nahi — approve band.
        gate = self.auth.authorize(actor_role, P_REFUND_PROCESS)
        if not gate.allowed or (actor_role or "").strip().upper() \
                not in (OWNER, ADMIN):
            self._log("refund_decision_blocked", ticket=ticket,
                      ticket_id=refund.ticket_id, project=refund.project,
                      actor_role=actor_role,
                      reason="refund approve sirf OWNER/ADMIN", now=now)
            return Decision(BLOCK, [
                f"{(actor_role or 'unknown').upper()} refund approve "
                "NAHI kar sakta, sirf OWNER/ADMIN"]), refund
        if refund.status != REFUND_REQUESTED:
            return Decision(BLOCK, [
                f"refund pehle se {refund.status} hai, dobara faisla "
                "band"]), refund
        if not approve:
            refund.status = REFUND_REJECTED
            refund.decided_by_role = (actor_role or "").strip().upper()
            refund.decided_at = now
            self._log("refund_rejected", ticket=ticket,
                      actor_role=actor_role,
                      reason=f"refund {refund_id} reject", now=now)
            return Decision(ALLOW, [f"refund {refund_id} reject hua"]), refund
        # Approve se pehle rakam phir jaancho — beech mein koi aur
        # refund ho gaya ho to bacha hua hissa hi seema hai.
        entry = self.ledger.entry(refund.payment_id)
        if entry is None or entry.status != VERIFIED:
            return Decision(BLOCK, [
                "payment ab VERIFIED nahi, refund approve band"]), refund
        if refund.amount > entry.amount - entry.refunded_amount:
            return Decision(BLOCK, [
                "refund rakam bache hue hisse se zyada ho gayi, "
                "approve band"]), refund
        ledger_refund_id = f"{refund.refund_id}-LEDGER"
        decision, ledger_entry = self.ledger.record_refund(
            refund.payment_id, ledger_refund_id, refund.amount, now=now)
        if not decision.allowed:
            self._log("refund_decision_blocked", ticket=ticket,
                      actor_role=actor_role,
                      reason="; ".join(decision.reasons), now=now)
            return decision, refund
        refund.status = REFUND_APPROVED
        refund.decided_by_role = (actor_role or "").strip().upper()
        refund.decided_at = now
        refund.ledger_refund_id = ledger_entry.payment_id
        self._log("refund_approved", ticket=ticket, actor_role=actor_role,
                  reason=f"refund {refund_id} {refund.amount} "
                         f"{refund.currency} ledger mein record, "
                         "asal paisa gateway phase mein", now=now)
        return Decision(ALLOW, [
            f"refund {refund_id} approve, ledger record bana"]), refund

    def approve_refund(self, refund_id: str, *, actor_role: str,
                       now: Optional[float] = None):
        """Refund approve sirf OWNER/ADMIN. SUPPORT BLOCK hai."""
        return self._decide_refund(refund_id, actor_role, True, now)

    def reject_refund(self, refund_id: str, *, actor_role: str,
                      now: Optional[float] = None):
        """Refund reject bhi sirf OWNER/ADMIN."""
        return self._decide_refund(refund_id, actor_role, False, now)

    # -- samay seema / alert ----------------------------------------------
    def check_sla(self, *, now: Optional[float] = None) -> list:
        """Der wale ticket par alert record banao. Ek ticket par ek
        kism (first_response / resolution) ka alert ek hi baar;
        dobara check par wahi alert phir nahi banta."""
        now = time.time() if now is None else now
        naye = []
        for ticket in self._tickets.values():
            checks = []
            if not ticket.first_response_at \
                    and now > ticket.first_response_target:
                checks.append(("first_response", ticket.first_response_target))
            if ticket.state not in (RESOLVED, CLOSED) \
                    and now > ticket.resolution_target:
                checks.append(("resolution", ticket.resolution_target))
            for kind, target in checks:
                key = (ticket.ticket_id, kind, target)
                if key in self._alert_keys:
                    continue
                self._alert_keys.add(key)
                alert = {
                    "ticket_id": ticket.ticket_id, "project": ticket.project,
                    "kind": kind, "target_at": target, "alert_at": now,
                    "state": ticket.state,
                    "reason": f"{kind} target paar ho gaya",
                }
                self._alerts.append(alert)
                naye.append(alert)
                self._log("sla_alert", ticket=ticket, old_state=ticket.state,
                          new_state=ticket.state,
                          reason=f"{kind} der alert", now=now)
        return naye

    def alerts(self, project: Optional[str] = None) -> list:
        return [dict(a) for a in self._alerts
                if project is None or a["project"] == project.upper()]

    # -- padhna ------------------------------------------------------------
    def ticket(self, ticket_id: str) -> Optional[Ticket]:
        return self._tickets.get(ticket_id)

    def tickets(self, project: Optional[str] = None,
                customer_id: Optional[str] = None,
                state: Optional[str] = None) -> list:
        rows = [t.public() for t in self._tickets.values()
                if (project is None or t.project == project.upper())
                and (customer_id is None or t.customer_id == customer_id)
                and (state is None or t.state == state.upper())]
        return sorted(rows, key=lambda r: (r["created_at"], r["ticket_id"]))

    def refund(self, refund_id: str) -> Optional[RefundRequest]:
        return self._refunds.get(refund_id)

    def refunds(self, ticket_id: Optional[str] = None,
                project: Optional[str] = None) -> list:
        rows = [r.public() for r in self._refunds.values()
                if (ticket_id is None or r.ticket_id == ticket_id)
                and (project is None or r.project == project.upper())]
        return sorted(rows, key=lambda r: (r["created_at"], r["refund_id"]))

    def summary(self) -> dict:
        """Project-wise ginti; teenon kabhi ek saath nahi ghulte."""
        out = {}
        for project in PRODUCTS:
            rows = [t for t in self._tickets.values()
                    if t.project == project]
            refunds = [r for r in self._refunds.values()
                       if r.project == project]
            out[project] = {
                "tickets": len(rows),
                "by_state": {s: sum(1 for t in rows if t.state == s)
                             for s in STATES},
                "refund_requested": sum(
                    1 for r in refunds if r.status == REFUND_REQUESTED),
                "refund_approved": sum(
                    1 for r in refunds if r.status == REFUND_APPROVED),
                "refund_approved_total": float(sum(
                    (r.amount for r in refunds
                     if r.status == REFUND_APPROVED), Decimal("0"))),
                "alerts": sum(1 for a in self._alerts
                              if a["project"] == project),
            }
        return out

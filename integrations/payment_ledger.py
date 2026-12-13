"""Kabir — Central Payment Ledger + Webhook Verification + Reconciliation.

ChatGPT Step 102 (paanchva module, 12 Dec 2026 Blackboard).

Niyam jo code mein bandhe hain:
  * KGF, HUB, BOT teenon ke hisaab ALAG — ek project ka payment
    doosre project ke order par verified nahi hoga.
  * Har entry: order id, payment id, amount, currency, project,
    status (verified / pending / failed / refunded / review), samay.
  * Duplicate payment id dobara entry BLOCK (idempotent) — wahi
    payload phir aaye to purani entry hi jawab hai, nayi entry nahi;
    alag amount ke saath aaye to conflict BLOCK, purani entry
    badalti nahi.
  * Amount / currency / order mismatch par entry VERIFIED nahi,
    REVIEW mein jayegi.
  * VERIFIED sirf sahi webhook signature (HMAC-SHA256) se banta hai.
    Secret sirf parameter se aata hai, kabhi store/log nahi hota.
    Body ka ``verified=True`` kabhi kaafi nahi — woh field padha hi
    nahi jata.
  * Subscription activation sirf VERIFIED ledger entry se.
  * BOT + India payment entry BLOCK (country gate lazmi, country
    sirf server/KYC record se). Default gate par Bot kahin ALLOW
    nahi; mock permitted desh sirf test mein.
  * Refund sirf asal VERIFIED payment se juda hoga; refund par
    commission ulta (reversal) record banta hai.
  * Audit log: har ledger badlav ka record, secret/signature bina.

Koi asal gateway call nahi, koi network nahi, koi asal payment
nahi, LIVE isse nahi khulta. Standard library only. Ye in-memory
khaaka hai; asal database/server phase alag hai.
"""
from __future__ import annotations

import hashlib
import hmac
import json
import time
from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation
from typing import Optional

try:  # package ke andar se bhi, seedha file se bhi chal sake
    from .core import ALLOW, BLOCK, WAIT, Decision
    from .country_access import BOT, HUB, KGF, PAYMENT, PRODUCTS, CountryAccessGate
except ImportError:  # pragma: no cover
    from core import ALLOW, BLOCK, WAIT, Decision
    from country_access import BOT, HUB, KGF, PAYMENT, PRODUCTS, CountryAccessGate

# Entry status — verified sirf signature se, baaki sab alag saaf.
VERIFIED = "verified"
PENDING = "pending"
FAILED = "failed"
REFUNDED = "refunded"
REVIEW = "review"
STATUSES = (VERIFIED, PENDING, FAILED, REFUNDED, REVIEW)

# Webhook event -> ledger status (gateway ke shabd, mock payload).
_EVENT_STATUS = {
    "payment.captured": VERIFIED,
    "payment.success": VERIFIED,
    "payment.pending": PENDING,
    "payment.failed": FAILED,
}


def _money(value) -> Optional[Decimal]:
    """Amount ko Decimal mein badlo; galat/negative/zero = None."""
    try:
        amount = Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError):
        return None
    if amount <= 0:
        return None
    return amount.quantize(Decimal("0.01"))


def verify_webhook_signature(raw_body: bytes, signature: str,
                             secret: str) -> bool:
    """HMAC-SHA256 signature jaancho. Secret sirf parameter hai —
    yahan store/log kahin nahi hota. Galat signature = False."""
    if not raw_body or not signature or not secret:
        return False
    expected = hmac.new(secret.encode("utf-8"), raw_body,
                        hashlib.sha256).hexdigest()
    given = signature.strip().lower()
    if given.startswith("sha256="):
        given = given[len("sha256="):]
    return hmac.compare_digest(expected, given)


@dataclass
class LedgerEntry:
    entry_id: str
    order_id: str
    payment_id: str
    amount: Decimal
    currency: str
    project: str
    status: str
    customer_id: str = ""
    country: str = ""
    kind: str = "payment"            # payment | refund
    linked_payment_id: str = ""      # refund kis payment se juda hai
    commission_amount: Decimal = Decimal("0.00")
    refunded_amount: Decimal = Decimal("0.00")
    source: str = ""                 # webhook | manual
    reasons: list = field(default_factory=list)
    created_at: float = 0.0
    updated_at: float = 0.0

    def public(self) -> dict:
        return {
            "entry_id": self.entry_id, "order_id": self.order_id,
            "payment_id": self.payment_id, "amount": float(self.amount),
            "currency": self.currency, "project": self.project,
            "status": self.status, "customer_id": self.customer_id,
            "country": self.country, "kind": self.kind,
            "linked_payment_id": self.linked_payment_id,
            "commission_amount": float(self.commission_amount),
            "refunded_amount": float(self.refunded_amount),
            "source": self.source, "reasons": list(self.reasons),
            "created_at": self.created_at, "updated_at": self.updated_at,
        }


@dataclass
class _Order:
    order_id: str
    project: str
    amount: Decimal
    currency: str
    customer_id: str
    country: str
    country_source: str
    commission_rate: Decimal = Decimal("0")   # 0..1, order par bandha


class PaymentLedger:
    """Teen project, ek ledger, hisaab alag-alag."""

    def __init__(self, country_gate: Optional[CountryAccessGate] = None) -> None:
        self._orders: dict[str, _Order] = {}
        self._entries: dict[str, LedgerEntry] = {}   # payment_id -> entry
        self._audit: list[dict] = []
        self._seq = 0
        # Default gate asal haalat hai: permitted list khali, approval 0.
        self.country_gate = country_gate or CountryAccessGate()

    # -- audit ------------------------------------------------------
    def _log(self, event: str, *, payment_id: str = "", order_id: str = "",
              project: str = "", old_status: str = "", new_status: str = "",
              reason: str = "", now: Optional[float] = None) -> None:
        # Secret/signature/raw body yahan kabhi nahi aata.
        self._audit.append({
            "event": event, "payment_id": payment_id, "order_id": order_id,
            "project": project, "old_status": old_status,
            "new_status": new_status, "reason": reason,
            "at": time.time() if now is None else now,
        })

    def audit_log(self) -> list:
        return [dict(row) for row in self._audit]

    # -- order registry ---------------------------------------------
    def register_order(self, order_id: str, project: str, amount,
                       currency: str, *, customer_id: str = "",
                       country: str = "", country_source: str = "client_claim",
                       commission_rate=0,
                       now: Optional[float] = None) -> Decision:
        """Order pehle bandho, taaki payment usi se milaaya ja sake.

        BOT+India order yahin BLOCK hai; country gate har project par
        lazmi hai aur country sirf server/KYC record se aayega.
        """
        project = (project or "").strip().upper()
        currency = (currency or "").strip().upper()
        money = _money(amount)
        if project not in PRODUCTS:
            return Decision(BLOCK, [f"unknown project {project!r}"])
        if not order_id or money is None or len(currency) != 3:
            return Decision(BLOCK, ["order id / amount / currency sahi nahi"])
        try:
            rate = Decimal(str(commission_rate))
        except (InvalidOperation, ValueError, TypeError):
            return Decision(BLOCK, ["commission rate sahi nahi"])
        if rate < 0 or rate > 1:
            return Decision(BLOCK, ["commission rate 0..1 ke beech ho"])
        gate = self.country_gate.check(project, PAYMENT, country,
                                       source=country_source)
        if not gate.allowed:
            self._log("order_blocked", order_id=order_id, project=project,
                      reason="; ".join(gate.reasons), now=now)
            return Decision(gate.status, list(gate.reasons))
        if order_id in self._orders:
            return Decision(BLOCK, ["duplicate order id, dobara register nahi"])
        self._orders[order_id] = _Order(
            order_id, project, money, currency, customer_id,
            gate.country, country_source, rate)
        self._log("order_registered", order_id=order_id, project=project,
                  reason=f"{money} {currency}", now=now)
        return Decision(ALLOW, [f"order {order_id} bandha, {project}"])

    # -- payment entry ----------------------------------------------
    def record_payment(self, order_id: str, payment_id: str, amount,
                       currency: str, *, project: str, status: str = PENDING,
                       customer_id: str = "", country: str = "",
                       country_source: str = "client_claim",
                       verified: bool = False,
                       now: Optional[float] = None):
        """Manual raasta: pending/failed/review hi ban sakta hai.

        ``verified=True`` yahan jaan-boojh kar nazarandaaz hai — body
        ka verified kabhi kaafi nahi. VERIFIED sirf sahi signature
        wale webhook se banta hai (handle_webhook).
        """
        del verified  # body ka daava saboot nahi hai
        if status == VERIFIED:
            status = REVIEW
        return self._record(order_id, payment_id, amount, currency,
                            project=project, status=status,
                            customer_id=customer_id, country=country,
                            country_source=country_source,
                            signature_verified=False, source="manual", now=now)

    def handle_webhook(self, raw_body: bytes, signature: str, secret: str,
                       *, now: Optional[float] = None):
        """Gateway webhook (mock payload). Galat signature = BLOCK,
        koi entry nahi. Sahi signature par hi VERIFIED ban sakta hai;
        payload ka apna ``verified`` field padha nahi jata."""
        now = time.time() if now is None else now
        if not verify_webhook_signature(raw_body, signature, secret):
            self._log("webhook_signature_blocked",
                      reason="galat signature, entry nahi bani", now=now)
            return Decision(BLOCK, ["webhook signature galat, BLOCK"]), None
        try:
            payload = json.loads(raw_body.decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            self._log("webhook_payload_blocked",
                      reason="payload JSON nahi hai", now=now)
            return Decision(BLOCK, ["webhook payload sahi nahi"]), None
        if not isinstance(payload, dict):
            return Decision(BLOCK, ["webhook payload sahi nahi"]), None
        status = _EVENT_STATUS.get(str(payload.get("event", "")).lower())
        if status is None:
            self._log("webhook_event_ignored",
                      payment_id=str(payload.get("payment_id", "")),
                      reason=f"unknown event {payload.get('event')!r}", now=now)
            return Decision(WAIT, ["unknown webhook event, review"]), None
        return self._record(
            str(payload.get("order_id", "")), str(payload.get("payment_id", "")),
            payload.get("amount"), str(payload.get("currency", "")),
            project=str(payload.get("project", "")), status=status,
            customer_id=str(payload.get("customer_id", "")),
            country=str(payload.get("country", "")),
            country_source=str(payload.get("country_source", "client_claim")),
            signature_verified=True, source="webhook", now=now)

    def _record(self, order_id, payment_id, amount, currency, *, project,
                status, customer_id, country, country_source,
                signature_verified, source, now):
        now = time.time() if now is None else now
        project = (project or "").strip().upper()
        currency = (currency or "").strip().upper()
        money = _money(amount)
        if project not in PRODUCTS or not payment_id or not order_id \
                or money is None or len(currency) != 3:
            return Decision(BLOCK, ["payment entry ke field sahi nahi"]), None

        # Country gate pehle: BOT+India entry banti hi nahi.
        gate = self.country_gate.check(project, PAYMENT, country,
                                       source=country_source)
        if not gate.allowed:
            self._log("payment_blocked_country", payment_id=payment_id,
                      order_id=order_id, project=project,
                      reason="; ".join(gate.reasons), now=now)
            return Decision(gate.status, list(gate.reasons)), None

        # Duplicate payment id: idempotent BLOCK, purani entry surakshit.
        old = self._entries.get(payment_id)
        if old is not None:
            same = (old.order_id == order_id and old.amount == money
                    and old.currency == currency and old.project == project)
            self._log("duplicate_payment_blocked", payment_id=payment_id,
                      order_id=order_id, project=project,
                      old_status=old.status,
                      reason="idempotent duplicate" if same
                             else "duplicate id, alag amount/order conflict",
                      now=now)
            return Decision(BLOCK, [
                "duplicate payment id, dobara entry nahi"
                if same else
                "duplicate payment id alag detail ke saath, conflict BLOCK"]), old

        reasons = []
        order = self._orders.get(order_id)
        if order is None:
            status, reasons = REVIEW, ["order ledger mein nahi, review"]
        elif order.project != project:
            status, reasons = REVIEW, [
                f"project mismatch: order {order.project}, payment {project}"]
        elif order.amount != money or order.currency != currency:
            status, reasons = REVIEW, [
                f"amount/currency mismatch: order {order.amount} "
                f"{order.currency}, payment {money} {currency}"]
        elif status == VERIFIED and not signature_verified:
            status, reasons = REVIEW, ["signature saboot nahi, verified nahi"]

        self._seq += 1
        commission = Decimal("0.00")
        if status == VERIFIED and order is not None:
            commission = (money * order.commission_rate).quantize(
                Decimal("0.01"))
        entry = LedgerEntry(
            entry_id=f"LED-{self._seq:06d}", order_id=order_id,
            payment_id=payment_id, amount=money, currency=currency,
            project=project, status=status, customer_id=customer_id,
            country=gate.country, commission_amount=commission,
            source=source, reasons=reasons, created_at=now, updated_at=now)
        self._entries[payment_id] = entry
        self._log("payment_recorded", payment_id=payment_id,
                  order_id=order_id, project=project, new_status=status,
                  reason="; ".join(reasons) or source, now=now)
        if status == REVIEW:
            return Decision(WAIT, reasons or ["review mein hai"]), entry
        return Decision(ALLOW, [f"payment {status} record hua"]), entry

    # -- refund ------------------------------------------------------
    def record_refund(self, payment_id: str, refund_id: str, amount, *,
                      now: Optional[float] = None):
        """Refund sirf asal VERIFIED payment se juda hoga. Refund par
        commission ulta record (reversal entry + audit) banta hai."""
        now = time.time() if now is None else now
        money = _money(amount)
        original = self._entries.get(payment_id)
        if original is None or original.kind != "payment":
            return Decision(BLOCK, ["asal payment ledger mein nahi"]), None
        if original.status not in (VERIFIED, REFUNDED):
            return Decision(BLOCK, [
                f"refund sirf verified payment par, ye {original.status} hai"]), None
        if not refund_id or money is None:
            return Decision(BLOCK, ["refund id / amount sahi nahi"]), None
        if refund_id in self._entries:
            self._log("duplicate_refund_blocked", payment_id=refund_id,
                      order_id=original.order_id, project=original.project,
                      reason="duplicate refund id", now=now)
            return Decision(BLOCK, ["duplicate refund id, dobara nahi"]), \
                self._entries[refund_id]
        bacha = original.amount - original.refunded_amount
        if money > bacha:
            return Decision(BLOCK, [
                f"refund amount bache hue {bacha} se zyada hai"]), None

        order = self._orders.get(original.order_id)
        rate = order.commission_rate if order else Decimal("0")
        reversal = (money * rate).quantize(Decimal("0.01"))
        self._seq += 1
        entry = LedgerEntry(
            entry_id=f"LED-{self._seq:06d}", order_id=original.order_id,
            payment_id=refund_id, amount=money, currency=original.currency,
            project=original.project, status=REFUNDED,
            customer_id=original.customer_id, country=original.country,
            kind="refund", linked_payment_id=payment_id,
            commission_amount=-reversal, source="manual",
            reasons=[f"refund of {payment_id}, commission reversal "
                     f"-{reversal}"], created_at=now, updated_at=now)
        self._entries[refund_id] = entry
        old_status = original.status
        original.refunded_amount += money
        if original.refunded_amount >= original.amount:
            original.status = REFUNDED
        original.updated_at = now
        self._log("refund_recorded", payment_id=refund_id,
                  order_id=original.order_id, project=original.project,
                  old_status=old_status, new_status=original.status,
                  reason=f"refund {money} {original.currency} of "
                         f"{payment_id}, commission reversal -{reversal}",
                  now=now)
        return Decision(ALLOW, ["refund record, commission ulta likha gaya"]), entry

    # -- padhna / reconciliation ------------------------------------
    def entry(self, payment_id: str) -> Optional[LedgerEntry]:
        return self._entries.get(payment_id)

    def entries(self, project: Optional[str] = None) -> list:
        rows = [e.public() for e in self._entries.values()
                if project is None or e.project == project.upper()]
        return sorted(rows, key=lambda r: (r["created_at"], r["entry_id"]))

    def reconciliation(self, project: Optional[str] = None) -> dict:
        """Project-wise hisaab: verified, refunded, net, commission net,
        review suchi. Teenon project kabhi ek saath nahi ghulte —
        project na diya to teeno alag-alag hisse milte hain."""
        projects = [project.upper()] if project else list(PRODUCTS)
        out = {}
        for proj in projects:
            rows = [e for e in self._entries.values() if e.project == proj]
            payments = [e for e in rows if e.kind == "payment"]
            refunds = [e for e in rows if e.kind == "refund"]
            verified = [e for e in payments
                        if e.status in (VERIFIED, REFUNDED)]
            verified_total = sum((e.amount for e in verified), Decimal("0"))
            refund_total = sum((e.amount for e in refunds), Decimal("0"))
            commission_net = sum((e.commission_amount for e in rows),
                                 Decimal("0"))
            out[proj] = {
                "entries": len(rows),
                "verified_count": len(verified),
                "verified_total": float(verified_total),
                "pending_count": sum(1 for e in payments
                                     if e.status == PENDING),
                "failed_count": sum(1 for e in payments
                                    if e.status == FAILED),
                "review": [e.payment_id for e in payments
                           if e.status == REVIEW],
                "refund_total": float(refund_total),
                "net_total": float(verified_total - refund_total),
                "commission_net": float(commission_net),
            }
        return out

    # -- subscription activation ------------------------------------
    def activate_subscription(self, subscription_service, payment_id: str,
                              plan_id: str, *, body_verified: bool = False,
                              now: Optional[float] = None) -> Decision:
        """Activation sirf VERIFIED ledger entry se. Request body ka
        ``body_verified=True`` jaan-boojh kar nazarandaaz hai."""
        del body_verified
        entry = self._entries.get(payment_id)
        if entry is None or entry.kind != "payment":
            return Decision(BLOCK, ["ledger entry nahi, activation band"])
        if entry.project != BOT:
            return Decision(BLOCK, [
                f"{entry.project} payment se Bot subscription nahi khulega"])
        if entry.status != VERIFIED:
            return Decision(BLOCK, [
                f"payment {entry.status} hai, verified nahi — "
                "activation band"])
        order = self._orders.get(entry.order_id)
        decision = subscription_service.activate(
            entry.customer_id, plan_id, entry.payment_id,
            float(entry.amount), entry.currency, verified=True,
            verified_by="webhook", now=now, country=entry.country,
            country_source=order.country_source if order else "client_claim")
        self._log("subscription_activation_attempt", payment_id=payment_id,
                  order_id=entry.order_id, project=BOT,
                  new_status=decision.status,
                  reason="; ".join(decision.reasons), now=now)
        return decision

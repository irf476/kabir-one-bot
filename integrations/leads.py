"""Kabir — Lead Funnel Backend Khaaka (terahva module).

Enquiry se paid customer tak ka raasta, teen project (KGF / HUB /
BOT) bilkul alag. Ye in-memory khaaka hai: asal form, database,
server aur message bhejna alag phase hai. Koi network, koi secret,
koi asal lead, koi asal payment, LIVE isse nahi khulta.

Niyam jo code mein bandhe hain:
  * Har enquiry record: project, naam, sampark (email/phone),
    desh (sirf server/KYC record se), UTM source/medium/campaign,
    samay, sthiti (NEW, CONTACTED, QUALIFIED, DEMO, PAID, LOST).
  * BOT + India lead BLOCK, unknown country BLOCK, client_claim
    BLOCK — country gate (ENQUIRY action) lazmi hai. Default gate
    par Bot kahin ALLOW nahi; mock permitted desh sirf test mein.
    KGF/HUB India ALLOW, worldwide review tak WAIT (lead nahi banta).
  * Duplicate pehchan: wahi project + wahi sampark + wahi interest
    ki khuli enquiry dobara aaye to nayi lead nahi banti, purani
    hi jawab hai (idempotent). Alag interest = alag enquiry.
  * Spam rok: ek sampark se ek project mein 24 ghante mein zyada
    se zyada 3 enquiry. Honeypot khaaka: chhupa field bhara ho ya
    form 2 second se kam mein bhara gaya ho to spam maan kar BLOCK,
    lead record nahi banta.
  * Marketing consent alag hai: enquiry dena marketing consent
    nahi hai. Consent sirf alag se diya jaye tabhi darj hota hai
    aur notifications module mein bhi wahi consent bandhta hai.
  * PAID sthiti sirf payment_ledger ki VERIFIED entry se banti
    hai (wahi project/order/customer). Body ka ``verified=True``
    ya ``paid=True`` daava kabhi kaafi nahi, padha hi nahi jata.
    Pending/review/failed/refunded payment par jhootha PAID BLOCK.
  * Follow-up notifications module se judkar chalta hai (seemit
    1/3/7 din, approved template, consent lazmi). Opt-out par
    queued follow-up turant band; PAID/LOST par bhi band.
  * Asal number report: enquiry/demo/paid ginati project-wise,
    zero hai to saaf zero. Jhoothi ginati kabhi nahi.
  * Audit log har badlav ka, sampark/naam bina (PII audit mein
    nahi jaata), secret bina.

Standard library only.
"""
from __future__ import annotations

import re
import time
from dataclasses import dataclass, field
from typing import Optional

try:  # package ke andar se bhi, seedha file se bhi chal sake
    from .core import ALLOW, BLOCK, WAIT, Decision
    from .country_access import (BOT, ENQUIRY, HUB, KGF, PRODUCTS,
                                 CountryAccessGate)
    from .notifications import NotificationService, banned_phrase
    from .payment_ledger import REFUNDED, VERIFIED, PaymentLedger
except ImportError:  # pragma: no cover
    from core import ALLOW, BLOCK, WAIT, Decision
    from country_access import (BOT, ENQUIRY, HUB, KGF, PRODUCTS,
                                CountryAccessGate)
    from notifications import NotificationService, banned_phrase
    from payment_ledger import REFUNDED, VERIFIED, PaymentLedger

# Lead sthiti — PAID sirf ledger saboot se, generic badlav se nahi.
NEW = "NEW"
CONTACTED = "CONTACTED"
QUALIFIED = "QUALIFIED"
DEMO = "DEMO"
PAID = "PAID"
LOST = "LOST"
STATUSES = (NEW, CONTACTED, QUALIFIED, DEMO, PAID, LOST)

# Aam badlav ka raasta. PAID yahan jaan-boojh kar nahi hai.
TRANSITIONS = {
    NEW: (CONTACTED, LOST),
    CONTACTED: (QUALIFIED, LOST),
    QUALIFIED: (DEMO, LOST),
    DEMO: (LOST,),
    PAID: (),
    LOST: (),
}
OPEN_STATUSES = (NEW, CONTACTED, QUALIFIED, DEMO)

# Spam rok: ek sampark, ek project, 24 ghante ki seema.
MAX_ENQUIRIES_PER_DAY = 3
DAY_SECONDS = 86400.0
# Honeypot khaaka: form itne second se kam mein bharna = bot shaq.
MIN_FILL_SECONDS = 2.0
# Duplicate khidki: itne din ke andar wahi enquiry duplicate hai.
DUPLICATE_WINDOW_DAYS = 30

_EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
_PHONE_RE = re.compile(r"^\+?\d{7,15}$")
_UTM_RE = re.compile(r"^[a-z0-9._-]{1,64}$")


def normalize_contact(contact: str) -> str:
    """Sampark saaf roop mein; galat ho to khali string.

    Email chhote akshar mein, phone sirf ank (aage + chalega).
    Duplicate/spam pehchan isi saaf roop par hoti hai, taaki
    'Asha@Example.com' aur 'asha@example.com' ek hi sampark hon.
    """
    raw = (contact or "").strip()
    if "@" in raw:
        email = raw.lower()
        return email if _EMAIL_RE.match(email) else ""
    phone = re.sub(r"[\s\-()]", "", raw)
    return phone if _PHONE_RE.match(phone) else ""


def mask_contact(contact: str) -> str:
    """Report/public roop mein sampark aadha chhupa rahega."""
    if "@" in contact:
        local, _, domain = contact.partition("@")
        return (local[:2] + "***@" + domain) if local else "***@" + domain
    return "***" + contact[-4:] if len(contact) >= 4 else "***"


@dataclass
class Lead:
    lead_id: str
    project: str
    name: str
    contact: str                 # saaf roop (email/phone)
    country: str
    country_source: str
    interest: str = ""           # kis cheez mein ruchi (plan/service)
    utm_source: str = ""
    utm_medium: str = ""
    utm_campaign: str = ""
    status: str = NEW
    marketing_consent: bool = False
    customer_id: str = ""        # order/customer se jod
    order_id: str = ""
    payment_id: str = ""         # PAID karne wali ledger entry
    reached_demo: bool = False
    reached_paid: bool = False
    reasons: list = field(default_factory=list)
    created_at: float = 0.0
    updated_at: float = 0.0

    def public(self) -> dict:
        return {
            "lead_id": self.lead_id, "project": self.project,
            "name": self.name, "contact": mask_contact(self.contact),
            "country": self.country, "interest": self.interest,
            "utm_source": self.utm_source,
            "utm_medium": self.utm_medium,
            "utm_campaign": self.utm_campaign,
            "status": self.status,
            "marketing_consent": self.marketing_consent,
            "customer_id": self.customer_id,
            "order_id": self.order_id, "payment_id": self.payment_id,
            "reached_demo": self.reached_demo,
            "reached_paid": self.reached_paid,
            "reasons": list(self.reasons),
            "created_at": self.created_at, "updated_at": self.updated_at,
        }


class LeadService:
    """Teen project, ek lead desk, record alag-alag.

    Ledger, notifications aur country gate saajha rehte hain taaki
    faisle kabhi takraayein nahi. Order engine diya jaye to PAID
    ke liye order ka CONFIRMED hona bhi lazmi hai.
    """

    def __init__(self, country_gate: Optional[CountryAccessGate] = None,
                 ledger: Optional[PaymentLedger] = None,
                 notifications: Optional[NotificationService] = None,
                 order_engine=None) -> None:
        self.order_engine = order_engine
        if ledger is None and order_engine is not None:
            ledger = order_engine.ledger
        self.ledger = ledger or PaymentLedger(country_gate=country_gate)
        self.country_gate = self.ledger.country_gate
        self.notifications = notifications or NotificationService(
            country_gate=self.country_gate)
        self._leads: dict[str, Lead] = {}
        self._audit: list[dict] = []
        self._seq = 0

    # -- audit ------------------------------------------------------
    def _log(self, event: str, lead: Optional[Lead] = None, *,
             lead_id: str = "", project: str = "", old_status: str = "",
             new_status: str = "", reason: str = "",
             now: Optional[float] = None) -> None:
        # Naam/sampark audit mein kabhi nahi — sirf pehchan number.
        self._audit.append({
            "event": event,
            "lead_id": lead.lead_id if lead else lead_id,
            "project": lead.project if lead else project,
            "old_status": old_status, "new_status": new_status,
            "reason": reason,
            "at": time.time() if now is None else now,
        })

    def audit_log(self) -> list:
        return [dict(row) for row in self._audit]

    # -- enquiry darj karna ------------------------------------------
    def create_lead(self, project: str, name: str, contact: str, *,
                    country: str = "",
                    country_source: str = "client_claim",
                    interest: str = "", utm_source: str = "",
                    utm_medium: str = "", utm_campaign: str = "",
                    marketing_consent: bool = False,
                    honeypot: str = "",
                    form_opened_at: Optional[float] = None,
                    lead_id: str = "",
                    now: Optional[float] = None):
        """Nayi enquiry NEW sthiti mein darj karo.

        Honeypot/spam/country BLOCK par lead record nahi banta.
        Duplicate enquiry par purani lead hi jawab hai.
        """
        now = time.time() if now is None else now
        project = (project or "").strip().upper()
        name = (name or "").strip()
        interest = (interest or "").strip()
        utm = {}
        for key, value in (("utm_source", utm_source),
                           ("utm_medium", utm_medium),
                           ("utm_campaign", utm_campaign)):
            utm[key] = (value or "").strip().lower()

        def blocked(reason, status=BLOCK):
            self._log("lead_blocked", lead_id=lead_id, project=project,
                      reason=reason, now=now)
            return Decision(status, [reason]), None

        if project not in PRODUCTS:
            return blocked(f"unknown project {project!r}")
        if not name or len(name) > 80:
            return blocked("naam sahi nahi")
        clean_contact = normalize_contact(contact)
        if not clean_contact:
            return blocked("sampark (email/phone) sahi nahi")
        bad = banned_phrase(name) or banned_phrase(interest)
        if bad:
            return blocked(f"vaada/tip wala shabd {bad!r}, BLOCK")
        for key, value in utm.items():
            if value and not _UTM_RE.match(value):
                return blocked(f"{key} sahi nahi: sirf chhote akshar, "
                               "ank, . _ - chalenge")

        # Honeypot khaaka: insaan chhupa field nahi bharta, aur
        # form 2 second se kam mein bhi nahi bharta.
        if (honeypot or "").strip():
            return blocked("honeypot bhara hai, spam maana gaya")
        if form_opened_at is not None and now - form_opened_at \
                < MIN_FILL_SECONDS:
            return blocked("form bahut jaldi bhara gaya, spam shaq")

        # Country gate: BOT+India, unknown, client_claim BLOCK;
        # KGF/HUB worldwide review tak WAIT.
        gate = self.country_gate.check(project, ENQUIRY, country,
                                       source=country_source)
        if not gate.allowed:
            self._log("lead_blocked_country", lead_id=lead_id,
                      project=project,
                      reason="; ".join(gate.reasons), now=now)
            return Decision(gate.status, list(gate.reasons)), None

        # Duplicate id: wahi detail idempotent, alag detail BLOCK.
        if lead_id and lead_id in self._leads:
            old = self._leads[lead_id]
            same = (old.project == project and old.contact == clean_contact
                    and old.interest == interest)
            self._log("duplicate_lead_id", old, old_status=old.status,
                      new_status=old.status,
                      reason="idempotent duplicate" if same
                             else "duplicate id, alag detail conflict",
                      now=now)
            if same:
                return Decision(ALLOW, [
                    f"lead {lead_id} pehle se hai, wahi jawab "
                    "(idempotent)"]), old
            return Decision(BLOCK, [
                "duplicate lead id alag detail ke saath, conflict "
                "BLOCK"]), old

        # Duplicate enquiry: wahi sampark + wahi interest, khuli
        # sthiti, khidki ke andar — nayi lead nahi banti.
        for old in self._leads.values():
            if (old.project == project and old.contact == clean_contact
                    and old.interest == interest
                    and old.status in OPEN_STATUSES
                    and now - old.created_at
                    <= DUPLICATE_WINDOW_DAYS * DAY_SECONDS):
                self._log("duplicate_enquiry", old,
                          old_status=old.status, new_status=old.status,
                          reason="wahi sampark/interest ki khuli "
                                 "enquiry pehle se hai", now=now)
                return Decision(ALLOW, [
                    f"duplicate enquiry: purani lead {old.lead_id} "
                    f"({old.status}) hi jawab hai, nayi nahi bani"]), old

        # Spam rok: ek sampark, ek project, 24 ghante ki seema.
        recent = sum(1 for old in self._leads.values()
                     if old.project == project
                     and old.contact == clean_contact
                     and now - old.created_at < DAY_SECONDS)
        if recent >= MAX_ENQUIRIES_PER_DAY:
            return blocked(
                f"spam rok: ek sampark se ek din mein "
                f"{MAX_ENQUIRIES_PER_DAY} se zyada enquiry nahi")

        if not lead_id:
            self._seq += 1
            lead_id = f"LEAD-{self._seq:06d}"
        lead = Lead(
            lead_id=lead_id, project=project, name=name,
            contact=clean_contact, country=gate.country,
            country_source=country_source, interest=interest,
            utm_source=utm["utm_source"], utm_medium=utm["utm_medium"],
            utm_campaign=utm["utm_campaign"],
            marketing_consent=bool(marketing_consent),
            created_at=now, updated_at=now)
        self._leads[lead_id] = lead
        if marketing_consent:
            # Consent notifications mein bhi bandha; enquiry apne
            # aap marketing consent kabhi nahi hai.
            self.notifications.set_consent(lead_id, project, True)
        self._log("lead_created", lead, new_status=NEW,
                  reason=(f"utm_source={lead.utm_source or 'direct'}, "
                          f"consent={'haan' if marketing_consent else 'nahi'}"),
                  now=now)
        return Decision(ALLOW, [f"lead {lead_id} darj, {project}, NEW"]), lead

    # -- sthiti badlav -------------------------------------------------
    def _move(self, lead: Lead, new_status: str, reason: str,
              now: float) -> None:
        old_status = lead.status
        lead.status = new_status
        lead.updated_at = now
        if new_status == DEMO:
            lead.reached_demo = True
        self._log("lead_status_changed", lead, old_status=old_status,
                  new_status=new_status, reason=reason, now=now)

    def transition(self, lead_id: str, new_status: str, *,
                   reason: str = "", now: Optional[float] = None):
        """Aam sthiti badlav. PAID yahan se kabhi nahi banta."""
        now = time.time() if now is None else now
        new_status = (new_status or "").strip().upper()
        lead = self._leads.get(lead_id)
        if lead is None:
            return Decision(BLOCK, ["lead nahi mili"]), None
        if new_status not in STATUSES:
            self._log("transition_blocked", lead, old_status=lead.status,
                      new_status=new_status, reason="unknown sthiti",
                      now=now)
            return Decision(BLOCK, [f"unknown sthiti {new_status!r}"]), lead
        if new_status == PAID:
            self._log("transition_blocked", lead, old_status=lead.status,
                      new_status=new_status,
                      reason="ledger saboot ke bina PAID nahi banta",
                      now=now)
            return Decision(BLOCK, [
                "PAID sirf ledger VERIFIED payment se banta hai "
                "(mark_paid), generic badlav se nahi"]), lead
        if new_status not in TRANSITIONS[lead.status]:
            self._log("transition_blocked", lead, old_status=lead.status,
                      new_status=new_status,
                      reason=f"{lead.status} -> {new_status} mana hai",
                      now=now)
            return Decision(BLOCK, [
                f"galat badlav: lead {lead.status} se {new_status} "
                "nahi ja sakti"]), lead
        self._move(lead, new_status, reason or "transition", now)
        if new_status == LOST:
            self.notifications.stop_followups(
                lead_id, lead.project, reason="lead LOST, follow-up band")
        return Decision(ALLOW, [f"lead {lead_id} ab {new_status} hai"]), lead

    # -- order jod + PAID ----------------------------------------------
    def link_order(self, lead_id: str, order_id: str, *,
                   customer_id: str = "",
                   now: Optional[float] = None):
        """Lead ko order/customer se jodo. Alag order dobara BLOCK."""
        now = time.time() if now is None else now
        lead = self._leads.get(lead_id)
        if lead is None or not order_id:
            return Decision(BLOCK, ["lead / order id sahi nahi"]), lead
        if lead.order_id and lead.order_id != order_id:
            self._log("link_order_blocked", lead, old_status=lead.status,
                      new_status=lead.status,
                      reason="lead pehle se alag order se judi hai",
                      now=now)
            return Decision(BLOCK, [
                "lead pehle se alag order se judi hai, conflict "
                "BLOCK"]), lead
        if lead.customer_id and customer_id \
                and lead.customer_id != customer_id:
            return Decision(BLOCK, [
                "lead pehle se alag customer se judi hai, conflict "
                "BLOCK"]), lead
        lead.order_id = order_id
        if customer_id:
            lead.customer_id = customer_id
        lead.updated_at = now
        self._log("lead_order_linked", lead, old_status=lead.status,
                  new_status=lead.status, reason=f"order {order_id}",
                  now=now)
        return Decision(ALLOW, [f"lead {lead_id} order {order_id} se judi"]), lead

    def mark_paid(self, lead_id: str, order_id: str, payment_id: str, *,
                  body_verified: bool = False, paid: bool = False,
                  now: Optional[float] = None):
        """Lead PAID sirf ledger ki VERIFIED entry se.

        Entry wahi project/order ki honi chahiye, customer mel
        khaye, poora refund na hua ho. Order engine diya gaya ho
        to order CONFIRMED (ya aage) bhi lazmi hai. Body ke
        ``verified``/``paid`` daave jaan-boojh kar nazarandaaz hain.
        """
        del body_verified, paid  # body ka daava saboot nahi hai
        now = time.time() if now is None else now
        lead = self._leads.get(lead_id)
        if lead is None:
            return Decision(BLOCK, ["lead nahi mili"]), None

        def blocked(reason, status=BLOCK):
            self._log("mark_paid_blocked", lead, old_status=lead.status,
                      new_status=lead.status, reason=reason, now=now)
            return Decision(status, [reason]), lead

        if lead.status == PAID:
            if lead.payment_id == payment_id and lead.order_id == order_id:
                return Decision(ALLOW, [
                    "lead pehle se PAID hai, wahi jawab "
                    "(idempotent)"]), lead
            return blocked("lead pehle se alag payment se PAID hai, "
                           "conflict BLOCK")
        if lead.status == LOST:
            return blocked("LOST lead PAID nahi ho sakti, nayi "
                           "enquiry lazmi hai")
        if lead.order_id and lead.order_id != order_id:
            return blocked("order lead se juda order se mel nahi khata")

        entry = self.ledger.entry(payment_id)
        if entry is None or entry.kind != "payment":
            return blocked("ledger entry nahi, jhootha PAID BLOCK")
        if entry.project != lead.project:
            return blocked(f"{entry.project} payment se {lead.project} "
                           "lead PAID nahi hogi (project alag)")
        if entry.order_id != order_id:
            return blocked("payment is order ka nahi hai")
        if lead.customer_id and entry.customer_id != lead.customer_id:
            return blocked("payment customer lead customer se mel "
                           "nahi khata")
        if entry.status == REFUNDED or entry.refunded_amount >= entry.amount:
            return blocked("payment refund ho chuka hai, PAID BLOCK")
        if entry.status != VERIFIED:
            return blocked(f"payment {entry.status} hai, verified "
                           "nahi — PAID BLOCK", status=WAIT)

        if self.order_engine is not None:
            order = self.order_engine.order(order_id)
            if order is None:
                return blocked("order engine mein order nahi mila")
            if order.project != lead.project or (
                    lead.customer_id
                    and order.customer_id != lead.customer_id):
                return blocked("order project/customer mel nahi khata")
            if order.state not in ("CONFIRMED", "ASSIGNED",
                                   "IN_PROGRESS", "COMPLETED"):
                return blocked(f"order {order.state} hai, CONFIRMED "
                               "nahi — PAID BLOCK", status=WAIT)

        lead.order_id = order_id
        lead.payment_id = payment_id
        if not lead.customer_id:
            lead.customer_id = entry.customer_id
        lead.reached_paid = True
        self._move(lead, PAID, f"ledger VERIFIED payment {payment_id}", now)
        self.notifications.stop_followups(
            lead_id, lead.project, reason="lead PAID, follow-up band")
        return Decision(ALLOW, [
            f"lead {lead_id} PAID, ledger VERIFIED payment "
            f"{payment_id}"]), lead

    # -- consent + follow-up -------------------------------------------
    def set_marketing_consent(self, lead_id: str, consent: bool, *,
                              now: Optional[float] = None) -> Decision:
        """Marketing consent alag se; mana karte hi follow-up band."""
        now = time.time() if now is None else now
        lead = self._leads.get(lead_id)
        if lead is None:
            return Decision(BLOCK, ["lead nahi mili"])
        lead.marketing_consent = bool(consent)
        lead.updated_at = now
        if consent:
            self.notifications.set_consent(lead_id, lead.project, True)
            self._log("marketing_consent_on", lead,
                      old_status=lead.status, new_status=lead.status,
                      reason="customer ne alag se consent diya", now=now)
            return Decision(ALLOW, ["marketing consent darj"])
        self.notifications.opt_out(lead_id, lead.project, now=now)
        self._log("marketing_consent_off", lead, old_status=lead.status,
                  new_status=lead.status,
                  reason="opt-out, queued follow-up band", now=now)
        return Decision(ALLOW, ["marketing band, follow-up roke gaye"])

    def schedule_followups(self, lead_id: str, *,
                           now: Optional[float] = None):
        """Lead par seemit follow-up (1/3/7 din) notifications se.

        Consent bina, PAID/LOST par, ya BOT+India par BLOCK —
        notifications module ki jaanch bhi saath chalti hai.
        """
        now = time.time() if now is None else now
        lead = self._leads.get(lead_id)
        if lead is None:
            return Decision(BLOCK, ["lead nahi mili"]), []
        if lead.status not in OPEN_STATUSES:
            self._log("followup_blocked", lead, old_status=lead.status,
                      new_status=lead.status,
                      reason=f"{lead.status} lead par follow-up nahi",
                      now=now)
            return Decision(BLOCK, [
                f"{lead.status} lead par follow-up band hai"]), []
        if not lead.marketing_consent:
            self._log("followup_blocked", lead, old_status=lead.status,
                      new_status=lead.status,
                      reason="marketing consent nahi hai", now=now)
            return Decision(BLOCK, [
                "marketing consent nahi hai, follow-up band "
                "(enquiry consent nahi hai)"]), []
        first_name = lead.name.split()[0] if lead.name.split() else "ji"
        decision, records = self.notifications.schedule_followups(
            lead_id, lead.project, lead_id, {"name": first_name},
            country=lead.country, country_source=lead.country_source,
            now=now)
        self._log("followup_scheduled" if decision.allowed
                  else "followup_blocked", lead,
                  old_status=lead.status, new_status=lead.status,
                  reason="; ".join(decision.reasons), now=now)
        return decision, records

    # -- padhna + asal number report ------------------------------------
    def lead(self, lead_id: str) -> Optional[Lead]:
        return self._leads.get(lead_id)

    def leads(self, project: Optional[str] = None,
              status: Optional[str] = None) -> list:
        rows = [lead.public() for lead in self._leads.values()
                if (project is None or lead.project == project.upper())
                and (status is None or lead.status == status.upper())]
        return sorted(rows, key=lambda r: (r["created_at"], r["lead_id"]))

    def report(self, project: Optional[str] = None) -> dict:
        """Asal ginati project-wise; zero hai to saaf zero.

        demo = kitni lead DEMO tak pahunchi, paid = kitni lead
        ledger VERIFIED payment se PAID hui. Teenon project kabhi
        ek saath nahi ghulte.
        """
        projects = [project.upper()] if project else list(PRODUCTS)
        out = {}
        for proj in projects:
            rows = [lead for lead in self._leads.values()
                    if lead.project == proj]
            by_status = {status: sum(1 for lead in rows
                                     if lead.status == status)
                         for status in STATUSES}
            utm_counts: dict[str, int] = {}
            for lead in rows:
                key = lead.utm_source or "direct"
                utm_counts[key] = utm_counts.get(key, 0) + 1
            enquiry = len(rows)
            paid = sum(1 for lead in rows if lead.reached_paid)
            out[proj] = {
                "enquiry": enquiry,
                "by_status": by_status,
                "demo": sum(1 for lead in rows if lead.reached_demo),
                "paid": paid,
                "lost": by_status[LOST],
                "open": sum(by_status[s] for s in OPEN_STATUSES),
                "marketing_consent": sum(
                    1 for lead in rows if lead.marketing_consent),
                "utm_source_counts": utm_counts,
                "paid_rate": (paid / enquiry) if enquiry else 0.0,
            }
        return out

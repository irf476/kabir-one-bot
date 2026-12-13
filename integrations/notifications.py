"""Notification + Customer Communication + Follow-up (Step 104).

Teen project (KGF / HUB / BOT) ki communication bilkul alag hai:
template, consent aur record project ke saath bandhe hain, ek
project ki consent doosre project par nahi chalti.

Niyam:
  * Message sirf APPROVED template se banta hai. Free-text body
    bhejne ka raasta hi nahi hai — sirf template_id + params.
  * Vaada / guaranteed profit / buy-sell tip wala template
    register bhi nahi hota aur queue bhi BLOCK hai. Params mein
    wahi shabd ghusaaye jaayein to bhi BLOCK.
  * Marketing aur follow-up ke liye customer consent lazmi hai;
    consent bina BLOCK. Transactional (order / payment / support /
    expiry reminder) alag hai, us par marketing consent nahi lagta.
  * Follow-up seemit hai: ek enquiry par zyada se zyada 3
    (1, 3, 7 din par). Customer mana kare (opt-out) to queued
    follow-up turant band (blocked) ho jaate hain.
  * Spam rok code mein hai: ek customer ko ek project se ek din
    mein marketing+follow-up zyada se zyada 2, transactional
    zyada se zyada 10. Seema scheduled din par lagti hai.
  * BOT + India ko Bot marketing/follow-up hamesha BLOCK hai.
    Marketing par country gate (ADS) bhi lagta hai: BOT sirf
    verified permitted desh mein, KGF/HUB India ya reviewed desh.
  * Har koshish ka record banta hai: project, customer, template,
    samay, status (queued / sent / failed / blocked) aur wajah.
  * Asal bhejna NAHI hota: ye sirf queue khaaka hai, koi network
    nahi. dispatch_due() due record ko sent/failed mark karta hai
    (asal channel — WhatsApp/email/SMS — server phase mein judega,
    tab bhi yahi jaanch dobara hogi).

Entitlement jod (EntitlementBridge): subscription plan sirf
CONFIRMED order (ledger VERIFIED payment) se khulta hai, order
expiry par band aur refund par radd. Purana subscription/order
code toda nahi gaya; bridge dono ko jodta hai.
"""
from __future__ import annotations

import re
import string
import time
from dataclasses import dataclass, field
from typing import Optional

try:  # package ke andar se bhi, seedha file se bhi chal sake
    from .core import ALLOW, BLOCK, Decision
    from .country_access import ADS, BOT, HUB, KGF, PRODUCTS, CountryAccessGate
except ImportError:  # pragma: no cover
    from core import ALLOW, BLOCK, Decision
    from country_access import ADS, BOT, HUB, KGF, PRODUCTS, CountryAccessGate

MARKETING = "marketing"
TRANSACTIONAL = "transactional"
FOLLOWUP = "followup"
CATEGORIES = (MARKETING, TRANSACTIONAL, FOLLOWUP)

QUEUED = "queued"
SENT = "sent"
FAILED = "failed"
BLOCKED = "blocked"
STATUSES = (QUEUED, SENT, FAILED, BLOCKED)

# Spam rok: ek din (scheduled din) ki seema, per customer per project.
MARKETING_DAILY_LIMIT = 2      # marketing + follow-up milakar
TRANSACTIONAL_DAILY_LIMIT = 10
MAX_FOLLOWUPS = 3
FOLLOWUP_OFFSET_DAYS = (1, 3, 7)

# Vaada / guaranteed profit / tip wale shabd. "Not guaranteed" jaisi
# saaf manaahi (disclaimer) pehle hata di jaati hai, taaki imaandaar
# disclaimer BLOCK na ho; uske baad bacha hua vaada BLOCK hai.
_NEGATIONS = (
    "not guaranteed", "no guarantee", "guarantee nahi",
    "profit ki guarantee nahi", "koi guarantee nahi",
    "guaranteed nahi", "return ki guarantee nahi",
)
_BANNED_PHRASES = (
    "guaranteed profit", "guarantee profit", "profit guarantee",
    "guaranteed return", "assured return", "pakka profit",
    "pakki kamai", "double money", "paisa double", "risk free profit",
    "risk-free profit", "bina risk profit", "100% profit",
    "buy now", "sell now", "buy tip", "sell tip", "buy/sell tip",
    "tip milegi", "target pakka", "pakka target", "jackpot",
    "raaton raat ameer", "guaranteed income", "fixed income guarantee",
)


def banned_phrase(text: str) -> str:
    """Vaada/tip wala shabd mile to woh shabd, warna khali string."""
    low = " " + re.sub(r"\s+", " ", (text or "").lower()) + " "
    for neg in _NEGATIONS:
        low = low.replace(neg, " ")
    for phrase in _BANNED_PHRASES:
        if phrase in low:
            return phrase
    return ""


@dataclass
class Template:
    template_id: str
    project: str
    category: str
    body: str
    approved: bool = False

    def placeholders(self) -> list:
        return [name for _, name, _, _ in string.Formatter().parse(self.body)
                if name]


@dataclass
class MessageRecord:
    message_id: str
    project: str
    customer_id: str
    template_id: str
    category: str
    country: str = ""
    enquiry_id: str = ""
    followup_step: int = 0
    rendered: str = ""
    status: str = QUEUED
    reason: str = ""
    created_at: float = 0.0
    scheduled_at: float = 0.0
    sent_at: float = 0.0

    def public(self) -> dict:
        return {
            "message_id": self.message_id, "project": self.project,
            "customer_id": self.customer_id,
            "template_id": self.template_id, "category": self.category,
            "country": self.country, "enquiry_id": self.enquiry_id,
            "followup_step": self.followup_step,
            "rendered": self.rendered, "status": self.status,
            "reason": self.reason, "created_at": self.created_at,
            "scheduled_at": self.scheduled_at, "sent_at": self.sent_at,
        }


def _builtin_templates() -> list:
    """Har project ke apne approved template; koi vaada/tip nahi."""
    labels = {KGF: "Kabir Growth Formula", HUB: "Kabir Global Hub",
              BOT: "Kabir One Bot"}
    rows = []
    for project, label in labels.items():
        p = project.lower()
        rows += [
            Template(f"{p}_order_confirmed", project, TRANSACTIONAL,
                     "Namaste {name}, aapka " + label +
                     " order {order_id} confirm ho gaya hai. "
                     "Detail aapke dashboard par hai.", True),
            Template(f"{p}_payment_received", project, TRANSACTIONAL,
                     "Namaste {name}, aapka " + label +
                     " payment mil gaya hai. Order {order_id} ki "
                     "rasid dashboard par hai.", True),
            Template(f"{p}_support_update", project, TRANSACTIONAL,
                     "Namaste {name}, aapke " + label +
                     " support ticket {ticket_id} par update hai: "
                     "{update}", True),
            Template(f"{p}_expiry_reminder", project, TRANSACTIONAL,
                     "Namaste {name}, aapka " + label +
                     " plan {expiry_date} ko khatm ho raha hai. "
                     "Renew karna ho to dashboard se karein.", True),
            Template(f"{p}_enquiry_followup", project, FOLLOWUP,
                     "Namaste {name}, aapne " + label +
                     " ke baare mein poochha tha. Koi sawal ho to "
                     "bataiye, hum step-by-step samjha denge. "
                     "Band karna ho to STOP likhiye.", True),
            Template(f"{p}_offer_update", project, MARKETING,
                     "Namaste {name}, " + label +
                     " par nayi jaankari uplabdh hai. Detail "
                     "website par dekhein. Band karna ho to "
                     "STOP likhiye.", True),
        ]
    return rows


class NotificationService:
    """Template + consent + queue khaaka. Asal bhejna nahi, network nahi."""

    def __init__(self, country_gate: Optional[CountryAccessGate] = None) -> None:
        self.country_gate = country_gate or CountryAccessGate()
        self._templates: dict[str, Template] = {}
        for tpl in _builtin_templates():
            self._templates[tpl.template_id] = tpl
        self._consent: dict[tuple, bool] = {}
        self._records: list[MessageRecord] = []
        self._seq = 0

    # -- template ---------------------------------------------------
    def register_template(self, template_id: str, project: str,
                          category: str, body: str, *,
                          approved: bool = False) -> Decision:
        """Naya template; vaada/tip wala register hi nahi hota."""
        project = (project or "").strip().upper()
        category = (category or "").strip().lower()
        if project not in PRODUCTS:
            return Decision(BLOCK, [f"unknown project {project!r}"])
        if category not in CATEGORIES:
            return Decision(BLOCK, [f"unknown category {category!r}"])
        if not template_id or not (body or "").strip():
            return Decision(BLOCK, ["template id / body khali hai"])
        bad = banned_phrase(body)
        if bad:
            return Decision(BLOCK, [
                f"template BLOCK: vaada/tip wala shabd {bad!r} hai — "
                "guaranteed profit ya buy-sell tip kabhi nahi"])
        old = self._templates.get(template_id)
        if old is not None and (old.project != project
                                or old.category != category
                                or old.body != body):
            return Decision(BLOCK, [
                "template id pehle se hai, alag detail conflict BLOCK"])
        self._templates[template_id] = Template(
            template_id, project, category, body, bool(approved))
        return Decision(ALLOW, [
            f"template {template_id} register, "
            f"{'approved' if approved else 'approval pending'}"])

    def template(self, template_id: str) -> Optional[Template]:
        return self._templates.get(template_id)

    # -- consent ------------------------------------------------------
    def set_consent(self, customer_id: str, project: str,
                    marketing: bool) -> Decision:
        project = (project or "").strip().upper()
        if project not in PRODUCTS or not customer_id:
            return Decision(BLOCK, ["project / customer sahi nahi"])
        if marketing:
            self._consent[(customer_id, project)] = True
            return Decision(ALLOW, [f"{project} marketing consent darj"])
        return self.opt_out(customer_id, project)

    def has_consent(self, customer_id: str, project: str) -> bool:
        return bool(self._consent.get((customer_id, project.upper())))

    def opt_out(self, customer_id: str, project: str, *,
                now: Optional[float] = None) -> Decision:
        """Mana karte hi queued marketing/follow-up turant band."""
        project = (project or "").strip().upper()
        if project not in PRODUCTS or not customer_id:
            return Decision(BLOCK, ["project / customer sahi nahi"])
        self._consent[(customer_id, project)] = False
        stopped = 0
        for rec in self._records:
            if rec.customer_id == customer_id and rec.project == project \
                    and rec.status == QUEUED \
                    and rec.category in (MARKETING, FOLLOWUP):
                rec.status = BLOCKED
                rec.reason = "customer ne mana kiya (opt-out), turant band"
                stopped += 1
        return Decision(ALLOW, [
            f"{project} marketing band, {stopped} queued message roke"])

    # -- queue --------------------------------------------------------
    def _new_record(self, project, customer_id, template_id, category,
                    country, enquiry_id, followup_step, now,
                    scheduled_at) -> MessageRecord:
        self._seq += 1
        rec = MessageRecord(
            message_id=f"MSG-{self._seq:06d}", project=project,
            customer_id=customer_id, template_id=template_id,
            category=category, country=(country or "").strip().upper(),
            enquiry_id=enquiry_id, followup_step=followup_step,
            created_at=now, scheduled_at=scheduled_at)
        self._records.append(rec)
        return rec

    def _day_count(self, customer_id, project, categories, day,
                   exclude_id: str = "") -> int:
        return sum(1 for r in self._records
                   if r.message_id != exclude_id
                   and r.customer_id == customer_id and r.project == project
                   and r.category in categories
                   and r.status in (QUEUED, SENT)
                   and int(r.scheduled_at // 86400) == day)

    def queue_message(self, customer_id: str, project: str,
                      template_id: str, params: Optional[dict] = None, *,
                      country: str = "",
                      country_source: str = "client_claim",
                      scheduled_at: Optional[float] = None,
                      enquiry_id: str = "", followup_step: int = 0,
                      now: Optional[float] = None):
        """Approved template se message queue karo; har koshish record.

        Free-text body ka koi raasta nahi hai. BLOCK par bhi record
        banta hai (status blocked, wajah ke saath), message nahi jaata.
        """
        now = time.time() if now is None else now
        scheduled_at = now if scheduled_at is None else scheduled_at
        project = (project or "").strip().upper()
        params = dict(params or {})
        tpl = self._templates.get(template_id)
        category = tpl.category if tpl else ""
        rec = self._new_record(project, customer_id, template_id, category,
                               country, enquiry_id, followup_step,
                               now, scheduled_at)

        def blocked(reason):
            rec.status = BLOCKED
            rec.reason = reason
            return Decision(BLOCK, [reason]), rec

        if project not in PRODUCTS or not customer_id:
            return blocked("project / customer sahi nahi, message band")
        if tpl is None:
            return blocked(f"template {template_id!r} nahi mila — sirf "
                           "approved template chalega, free-text band")
        if tpl.project != project:
            return blocked(f"template {template_id} {tpl.project} ka hai, "
                           f"{project} par nahi chalega (project alag)")
        if not tpl.approved:
            return blocked(f"template {template_id} approved nahi hai")
        bad = banned_phrase(tpl.body)
        if bad:
            return blocked(f"template mein vaada/tip wala shabd {bad!r}, BLOCK")
        for key, value in params.items():
            bad = banned_phrase(str(value))
            if bad:
                return blocked(f"param {key} mein vaada/tip wala shabd "
                               f"{bad!r}, BLOCK")
        missing = [n for n in tpl.placeholders() if n not in params]
        if missing:
            return blocked(f"template ke param adhoore hain: {missing}")

        if tpl.category in (MARKETING, FOLLOWUP):
            if project == BOT and rec.country == "IN":
                return blocked("BOT+India marketing BLOCK: Kabir One Bot "
                               "India mein band hai jab tak permission "
                               "aur broker likhit manzoori na mile")
            if not self.has_consent(customer_id, project):
                return blocked(f"{project} marketing consent nahi hai, "
                               "message band (transactional alag hai)")
            gate = self.country_gate.check(project, ADS, country,
                                           source=country_source)
            if not gate.allowed:
                return blocked("; ".join(gate.reasons))

        day = int(scheduled_at // 86400)
        if tpl.category in (MARKETING, FOLLOWUP):
            if self._day_count(customer_id, project,
                               (MARKETING, FOLLOWUP), day, rec.message_id) \
                    >= MARKETING_DAILY_LIMIT:
                return blocked(
                    f"spam rok: ek din mein {MARKETING_DAILY_LIMIT} se "
                    "zyada marketing/follow-up nahi")
        elif self._day_count(customer_id, project,
                             (TRANSACTIONAL,), day, rec.message_id) \
                >= TRANSACTIONAL_DAILY_LIMIT:
            return blocked(
                f"spam rok: ek din mein {TRANSACTIONAL_DAILY_LIMIT} se "
                "zyada transactional nahi")

        rec.rendered = tpl.body.format(
            **{k: str(v) for k, v in params.items()})
        rec.status = QUEUED
        rec.reason = "queue mein hai, asal bhejna server phase mein"
        return Decision(ALLOW, [f"message {rec.message_id} queued"]), rec

    # -- follow-up ------------------------------------------------------
    def schedule_followups(self, customer_id: str, project: str,
                           enquiry_id: str, params: Optional[dict] = None, *,
                           country: str = "",
                           country_source: str = "client_claim",
                           now: Optional[float] = None):
        """Ek enquiry par seemit follow-up: 1, 3, 7 din (zyada se zyada 3).

        Wahi enquiry dobara schedule ho to wahi queued record wapas
        (idempotent), naye nahi bante. Consent/country BLOCK ho to
        pehli koshish blocked record ke saath ruk jaati hai.
        """
        now = time.time() if now is None else now
        project = (project or "").strip().upper()
        existing = [r for r in self._records
                    if r.enquiry_id == enquiry_id and enquiry_id
                    and r.customer_id == customer_id
                    and r.project == project and r.category == FOLLOWUP
                    and r.status == QUEUED]
        if existing:
            return Decision(ALLOW, [
                "follow-up pehle se scheduled hai (idempotent)"]), existing
        made = []
        for step, offset in enumerate(FOLLOWUP_OFFSET_DAYS, start=1):
            decision, rec = self.queue_message(
                customer_id, project,
                f"{project.lower()}_enquiry_followup", params,
                country=country, country_source=country_source,
                scheduled_at=now + offset * 86400,
                enquiry_id=enquiry_id, followup_step=step, now=now)
            made.append(rec)
            if not decision.allowed:
                return decision, made
        return Decision(ALLOW, [
            f"{len(made)} follow-up scheduled (1, 3, 7 din)"]), made

    def stop_followups(self, customer_id: str, project: str, *,
                       reason: str = "customer ne mana kiya") -> Decision:
        """Follow-up band (mana / jawab mil gaya); consent waisa hi."""
        project = (project or "").strip().upper()
        stopped = 0
        for rec in self._records:
            if rec.customer_id == customer_id and rec.project == project \
                    and rec.category == FOLLOWUP and rec.status == QUEUED:
                rec.status = BLOCKED
                rec.reason = reason
                stopped += 1
        return Decision(ALLOW, [f"{stopped} follow-up band"])

    # -- dispatch khaaka --------------------------------------------------
    def dispatch_due(self, *, now: Optional[float] = None,
                     fail_message_ids=()) -> list:
        """Due queued record sent/failed mark karo. Network NAHI hai.

        Bhejne se pehle consent aur BOT+India dobara jaancha jaata
        hai — queue ke baad mana kiya ho to message blocked rahega.
        Asal channel judega to yahi jaanch wahan bhi lazmi hogi.
        """
        now = time.time() if now is None else now
        fail = set(fail_message_ids or ())
        done = []
        for rec in sorted(self._records,
                          key=lambda r: (r.scheduled_at, r.message_id)):
            if rec.status != QUEUED or rec.scheduled_at > now:
                continue
            if rec.category in (MARKETING, FOLLOWUP):
                if rec.project == BOT and rec.country == "IN":
                    rec.status = BLOCKED
                    rec.reason = "BOT+India marketing BLOCK"
                    done.append(rec)
                    continue
                if not self.has_consent(rec.customer_id, rec.project):
                    rec.status = BLOCKED
                    rec.reason = "consent nahi / opt-out, bhejna band"
                    done.append(rec)
                    continue
            if rec.message_id in fail:
                rec.status = FAILED
                rec.reason = "channel fail (khaaka, asal bhejna nahi hua)"
            else:
                rec.status = SENT
                rec.sent_at = now
                rec.reason = "queue se nikla (khaaka, asal bhejna nahi hua)"
            done.append(rec)
        return done

    # -- record padhna ------------------------------------------------------
    def records(self, project: Optional[str] = None,
                customer_id: str = "",
                status: Optional[str] = None) -> list:
        rows = [r.public() for r in self._records
                if (project is None or r.project == project.upper())
                and (not customer_id or r.customer_id == customer_id)
                and (status is None or r.status == status)]
        return sorted(rows, key=lambda r: (r["created_at"],
                                           r["message_id"]))


class EntitlementBridge:
    """CONFIRMED order -> subscription plan; expiry/refund -> band.

    Order engine aur subscription service dono purane module hain;
    bridge unhe jodta hai, koi purana raasta nahi todta. Plan tabhi
    khulta hai jab order ka check_access ALLOW ho (CONFIRMED state,
    ledger VERIFIED payment, expiry baaki, refund nahi). Caller ka
    ``verified=True`` daava yahan aata hi nahi.
    """

    def __init__(self, order_engine, subscription_service) -> None:
        self.orders = order_engine
        self.subs = subscription_service

    def activate_from_order(self, order_id: str,
                            plan_id: str = "", *,
                            now: Optional[float] = None) -> Decision:
        now = time.time() if now is None else now
        order = self.orders.order(order_id)
        if order is None:
            return Decision(BLOCK, ["order nahi mila, plan band"])
        if order.project != BOT:
            return Decision(BLOCK, [
                f"{order.project} order se Bot subscription nahi "
                "khulega (project alag)"])
        plan_id = plan_id or (order.item_id or "").replace("-", "_")
        if not plan_id:
            return Decision(BLOCK, ["plan pehchan nahi hai, plan band"])
        access = self.orders.check_access(
            order.customer_id, BOT, order_id=order_id, now=now)
        if not access.allowed:
            return Decision(BLOCK, [
                "plan sirf CONFIRMED order se khulega: "
                + "; ".join(access.reasons)])
        current = self.subs.status(order.customer_id, now=now)
        if current.get("active") and current.get("plan") == plan_id:
            return Decision(ALLOW, [
                "plan pehle se active hai, wahi order (idempotent)"])
        return self.subs.activate(
            order.customer_id, plan_id, order.payment_id,
            float(order.amount), order.currency, verified=True,
            verified_by="order_ledger", now=now,
            country=order.country, country_source=order.country_source)

    def sync_from_order(self, order_id: str, *,
                        now: Optional[float] = None) -> Decision:
        """Order ki haalat subscription par laagu karo.

        Refund (pending ya ho chuka) par subscription radd, order
        entitlement expiry par subscription band, warna chalu.
        """
        now = time.time() if now is None else now
        order = self.orders.order(order_id)
        if order is None:
            return Decision(BLOCK, ["order nahi mila"])
        if self.subs.status(order.customer_id, now=now)["status"] == "none":
            return Decision(BLOCK, ["subscription nahi mila"])
        if order.state in ("REFUND_PENDING", "REFUNDED"):
            return self.subs.refund(
                order.customer_id,
                reason=f"order {order_id} {order.state}")
        access = self.orders.check_access(
            order.customer_id, BOT, order_id=order_id, now=now)
        if not access.allowed:
            return self.subs.expire(
                order.customer_id,
                reason=f"order {order_id} access band: "
                       + "; ".join(access.reasons))
        return Decision(ALLOW, ["subscription chalu hai, order confirmed"])

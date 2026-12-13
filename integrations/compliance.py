"""Kabir — Legal Compliance + Privacy + Security + Audit.

ChatGPT Step 107 (dasva module, 12 Dec 2026 Blackboard).

Niyam jo code mein bandhe hain:
  * KGF, HUB, BOT teenon ke legal record BILKUL ALAG — ek project
    ka document, consent, data record ya incident doosre project
    mein dikhta/judta hi nahi (mix BLOCK).
  * Legal document version register: DRAFT -> APPROVED -> PUBLISHED.
    Publish sirf OWNER kar sakta hai, owner approval ref ke bina
    BLOCK. Naya version publish hone par purana SUPERSEDED hota
    hai lekin uska record hamesha barkarar rehta hai — delete ya
    badlaav ka koi raasta nahi. Document ka asal text yahan store
    nahi hota, sirf uska SHA-256 hash record hota hai.
  * Consent saboot alag-alag: marketing consent aur transactional
    consent ek doosre ka badal nahi. Marketing consent wapas lete
    hi notifications mein queued marketing/follow-up turant band
    (opt_out joda hai); transactional par iska asar nahi.
    Consent ka poora itihaas append-only hai.
  * Data retention: samay (retention din) poora hone par record
    delete/review list mein aata hai. Legal hold laga ho to
    delete BLOCK — pehle OWNER hold hataye, tabhi aage.
    Samay se pehle delete bhi BLOCK. Delete ke baad bhi tombstone
    record (kab, kisne) barkarar rehta hai; asal data yahan kabhi
    store hi nahi hota.
  * Security incident record: gambhirta (low/medium/high/
    critical), samay aur sthiti (open -> investigating ->
    resolved -> closed) bandhi hai, ulta kadam BLOCK.
    Secret (password/OTP/token/api key jaisi cheez) incident ya
    audit detail mein record hi nahi hota — aate hi BLOCK.
  * Audit history append-only hai aur hash chain se bandhi hai:
    har entry pichli entry ke hash ko jodti hai, beech mein kuch
    badla gaya to verify() pakad lega. Delete/update ka koi
    method hi nahi hai.
  * Bot desh anumati: har desh ke liye legal, broker likhit aur
    owner — teeno approval ALAG record hote hain, teeno ke bina
    desh BLOCK. Ek desh ka approval doosre desh ko nahi kholta
    (worldwide auto kabhi nahi). Koi bhi approval expire ya
    radd (revoke) ho to desh turant band.
  * India (IN) is register se kabhi nahi khulta — teeno approval
    record ho jayein tab bhi Bot India paper OFF aur LIVE OFF
    barkarar hai; India kholna ho to permission + broker likhit
    manzoori ke baad code alag se badalna hoga. LIVE is module
    se kisi desh mein nahi khulta — ye sirf anumati ka saboot
    register hai, LIVE gate alag hai.

Koi network nahi, koi secret nahi, koi asal data nahi, LIVE
nahi. Standard library only. Ye in-memory khaaka hai; asal
database/server/legal review phase alag hai.
"""
from __future__ import annotations

import hashlib
import json
import re
import time
from dataclasses import dataclass, field
from typing import Optional

try:  # package ke andar se bhi, seedha file se bhi chal sake
    from .core import ALLOW, BLOCK, DISABLED, Decision
    from .country_access import BOT, HUB, KGF, PRODUCTS, _ISO_ALPHA2
except ImportError:  # pragma: no cover
    from core import ALLOW, BLOCK, DISABLED, Decision
    from country_access import BOT, HUB, KGF, PRODUCTS, _ISO_ALPHA2

# Roles (auth.py se mel; yahan sirf naam jaanchte hain).
OWNER = "OWNER"
ADMIN = "ADMIN"
SUPPORT = "SUPPORT"
DEVELOPER = "DEVELOPER"
AUDITOR = "AUDITOR"
CUSTOMER = "CUSTOMER"

# Legal document sthiti.
DRAFT = "draft"
APPROVED = "approved"
PUBLISHED = "published"
SUPERSEDED = "superseded"
DOC_STATUSES = (DRAFT, APPROVED, PUBLISHED, SUPERSEDED)
DOC_TYPES = ("terms", "privacy", "refund", "risk_disclosure",
             "disclaimer", "vendor_terms", "partner_terms",
             "affiliate_terms", "grievance", "cookie")

# Consent kism — marketing aur transactional kabhi ek nahi.
MARKETING = "marketing"
TRANSACTIONAL = "transactional"
CONSENT_KINDS = (MARKETING, TRANSACTIONAL)

# Incident gambhirta aur sthiti.
SEVERITIES = ("low", "medium", "high", "critical")
INCIDENT_OPEN = "open"
INCIDENT_INVESTIGATING = "investigating"
INCIDENT_RESOLVED = "resolved"
INCIDENT_CLOSED = "closed"
_INCIDENT_NEXT = {
    INCIDENT_OPEN: (INCIDENT_INVESTIGATING,),
    INCIDENT_INVESTIGATING: (INCIDENT_RESOLVED,),
    INCIDENT_RESOLVED: (INCIDENT_CLOSED, INCIDENT_INVESTIGATING),
    INCIDENT_CLOSED: (),
}

# Bot desh anumati ke teen alag approval.
APPROVAL_LEGAL = "legal"
APPROVAL_BROKER = "broker_written"
APPROVAL_OWNER = "owner"
APPROVAL_KINDS = (APPROVAL_LEGAL, APPROVAL_BROKER, APPROVAL_OWNER)

# Secret kabhi record nahi: key ke naam aur text ke pattern dono.
_SECRET_KEY_PARTS = ("password", "passwd", "otp", "secret", "token",
                     "api_key", "apikey", "private_key", "cvv",
                     "card_number", "auth_key", "session_key")
_SECRET_TEXT = re.compile(
    r"(password|passwd|otp|api[ _-]?key|secret|token|private[ _-]?key"
    r"|cvv|bearer)\s*[:=]\s*\S+", re.IGNORECASE)


def secret_reason(value) -> str:
    """Secret jaisi cheez mile to wajah, warna khali string."""
    if isinstance(value, dict):
        for key, item in value.items():
            low = str(key).strip().lower()
            if any(part in low for part in _SECRET_KEY_PARTS):
                return f"secret wala field {key!r} record nahi hoga"
            found = secret_reason(item)
            if found:
                return found
    elif isinstance(value, (list, tuple)):
        for item in value:
            found = secret_reason(item)
            if found:
                return found
    elif isinstance(value, str) and _SECRET_TEXT.search(value):
        return "secret jaisi value text mein hai, record nahi hogi"
    return ""


def _project(value: str) -> str:
    return (value or "").strip().upper()


def _role(value: str) -> str:
    return (value or "").strip().upper()


def _hash_payload(payload: dict) -> str:
    raw = json.dumps(payload, sort_keys=True, ensure_ascii=False,
                     default=str).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


# ---------------------------------------------------------------- audit
@dataclass(frozen=True)
class AuditEntry:
    seq: int
    at: float
    actor: str
    action: str
    project: str
    detail: dict
    prev_hash: str
    entry_hash: str


class AuditLog:
    """Append-only audit history, hash chain se bandhi.

    Delete/update ka method hi nahi hai. entries() copy deta hai,
    asal list bahar se badli nahi ja sakti. Beech ki entry badli
    jaye to verify() False dega.
    """

    GENESIS = "0" * 64

    def __init__(self) -> None:
        self._entries: list = []

    def append(self, actor: str, action: str, project: str = "",
               detail: Optional[dict] = None, *,
               now: Optional[float] = None) -> tuple:
        detail = dict(detail or {})
        bad = secret_reason(detail) or secret_reason(action)
        if bad:
            return Decision(BLOCK, [f"audit BLOCK: {bad}"]), None
        if not (actor or "").strip() or not (action or "").strip():
            return Decision(BLOCK, ["audit actor/action khali hai"]), None
        prev = self._entries[-1].entry_hash if self._entries \
            else self.GENESIS
        entry = AuditEntry(
            seq=len(self._entries) + 1,
            at=time.time() if now is None else float(now),
            actor=actor.strip(), action=action.strip(),
            project=_project(project), detail=detail,
            prev_hash=prev, entry_hash="")
        digest = _hash_payload({
            "seq": entry.seq, "at": entry.at, "actor": entry.actor,
            "action": entry.action, "project": entry.project,
            "detail": entry.detail, "prev_hash": entry.prev_hash})
        entry = AuditEntry(**{**entry.__dict__, "entry_hash": digest})
        self._entries.append(entry)
        return Decision(ALLOW, [f"audit #{entry.seq} darj"]), entry

    def entries(self, project: Optional[str] = None) -> list:
        rows = list(self._entries)
        if project is not None:
            rows = [e for e in rows if e.project == _project(project)]
        return rows

    def verify(self) -> bool:
        prev = self.GENESIS
        for index, entry in enumerate(self._entries, start=1):
            if entry.seq != index or entry.prev_hash != prev:
                return False
            digest = _hash_payload({
                "seq": entry.seq, "at": entry.at, "actor": entry.actor,
                "action": entry.action, "project": entry.project,
                "detail": entry.detail, "prev_hash": entry.prev_hash})
            if digest != entry.entry_hash:
                return False
            prev = entry.entry_hash
        return True


# ------------------------------------------------------- legal documents
@dataclass
class LegalDocument:
    document_id: str
    project: str
    doc_type: str
    version: int
    content_hash: str
    status: str = DRAFT
    created_by: str = ""
    created_at: float = 0.0
    approved_by: str = ""
    approval_ref: str = ""
    approved_at: Optional[float] = None
    published_by: str = ""
    owner_approval_ref: str = ""
    published_at: Optional[float] = None
    superseded_at: Optional[float] = None

    def public(self) -> dict:
        return dict(self.__dict__)


# ---------------------------------------------------------------- consent
@dataclass
class ConsentEvent:
    customer_id: str
    project: str
    kind: str
    granted: bool
    source: str
    at: float


# -------------------------------------------------------------- retention
@dataclass
class DataRecord:
    record_id: str
    project: str
    category: str
    customer_id: str
    created_at: float
    retention_days: int
    legal_hold: bool = False
    hold_ref: str = ""
    status: str = "active"          # active / deleted (tombstone)
    deleted_by: str = ""
    deleted_at: Optional[float] = None

    @property
    def expires_at(self) -> float:
        return self.created_at + self.retention_days * 86400


# --------------------------------------------------------------- incident
@dataclass
class Incident:
    incident_id: str
    project: str
    severity: str
    title: str
    detail: str
    status: str = INCIDENT_OPEN
    reported_by: str = ""
    reported_at: float = 0.0
    updated_at: float = 0.0
    resolution: str = ""


# ------------------------------------------------------- desh anumati
@dataclass
class CountryApproval:
    country: str
    kind: str
    ref: str
    recorded_by: str
    recorded_at: float
    expires_at: float
    revoked: bool = False
    revoked_by: str = ""
    revoked_at: Optional[float] = None

    def valid(self, now: float) -> bool:
        return not self.revoked and self.expires_at > now


class ComplianceService:
    """Legal + privacy + security + audit ka ek bandha khaaka.

    notifications diya jaye to marketing consent wapas lete hi
    queued marketing turant band hota hai (opt_out).
    """

    def __init__(self, notifications=None) -> None:
        self.notifications = notifications
        self.audit = AuditLog()
        self._documents: dict = {}
        self._doc_seq = 0
        self._consent_events: list = []
        self._consent_state: dict = {}   # (customer, project, kind)
        self._data_records: dict = {}
        self._incidents: dict = {}
        self._incident_seq = 0
        self._approvals: dict = {}       # (country, kind) -> record

    # ---------------------------------------------------- legal document
    def create_document(self, project: str, doc_type: str, *,
                        content: str = "", content_hash: str = "",
                        actor_role: str = "", actor: str = "",
                        now: Optional[float] = None) -> tuple:
        project = _project(project)
        doc_type = (doc_type or "").strip().lower()
        if project not in PRODUCTS:
            return Decision(BLOCK, [f"unknown project {project!r}"]), None
        if doc_type not in DOC_TYPES:
            return Decision(BLOCK, [f"unknown doc type {doc_type!r}"]), None
        if _role(actor_role) not in (OWNER, ADMIN, DEVELOPER):
            return Decision(BLOCK, [
                "legal document draft sirf OWNER/ADMIN/DEVELOPER "
                "bana sakta hai"]), None
        digest = (content_hash or "").strip().lower()
        if content:
            digest = hashlib.sha256(content.encode("utf-8")).hexdigest()
        if not re.fullmatch(r"[0-9a-f]{64}", digest or ""):
            return Decision(BLOCK, [
                "document content ya sahi SHA-256 hash lazmi hai"]), None
        same = [d for d in self._documents.values()
                if d.project == project and d.doc_type == doc_type]
        if any(d.content_hash == digest and d.status != SUPERSEDED
               for d in same):
            return Decision(BLOCK, [
                "yehi content pehle se register hai, naya version "
                "bina badlaav BLOCK"]), None
        self._doc_seq += 1
        doc = LegalDocument(
            document_id=f"DOC-{self._doc_seq:06d}", project=project,
            doc_type=doc_type,
            version=max([d.version for d in same], default=0) + 1,
            content_hash=digest, created_by=actor or _role(actor_role),
            created_at=time.time() if now is None else float(now))
        self._documents[doc.document_id] = doc
        self.audit.append(doc.created_by, "legal_document_draft",
                          project, {"document_id": doc.document_id,
                                    "doc_type": doc_type,
                                    "version": doc.version},
                          now=doc.created_at)
        return Decision(ALLOW, [
            f"{project} {doc_type} v{doc.version} draft darj "
            f"({doc.document_id})"]), doc

    def document(self, document_id: str,
                 project: Optional[str] = None) -> Optional[LegalDocument]:
        doc = self._documents.get(document_id)
        if doc is None:
            return None
        if project is not None and doc.project != _project(project):
            return None        # doosre project ka record nahi dikhega
        return doc

    def documents(self, project: str,
                  doc_type: Optional[str] = None) -> list:
        rows = [d for d in self._documents.values()
                if d.project == _project(project)]
        if doc_type:
            rows = [d for d in rows
                    if d.doc_type == doc_type.strip().lower()]
        return sorted(rows, key=lambda d: (d.doc_type, d.version))

    def published_document(self, project: str,
                           doc_type: str) -> Optional[LegalDocument]:
        for doc in self.documents(project, doc_type):
            if doc.status == PUBLISHED:
                return doc
        return None

    def approve_document(self, document_id: str, *, actor_role: str,
                         approval_ref: str, actor: str = "",
                         now: Optional[float] = None) -> Decision:
        doc = self._documents.get(document_id)
        if doc is None:
            return Decision(BLOCK, ["document mila nahi"])
        if _role(actor_role) not in (OWNER, ADMIN):
            return Decision(BLOCK, [
                "legal document approve sirf OWNER/ADMIN kar sakta hai"])
        if not (approval_ref or "").strip():
            return Decision(BLOCK, ["approval ref khali hai"])
        if doc.status != DRAFT:
            return Decision(BLOCK, [
                f"document {doc.status} hai, approve sirf draft hota hai"])
        doc.status = APPROVED
        doc.approved_by = actor or _role(actor_role)
        doc.approval_ref = approval_ref.strip()
        doc.approved_at = time.time() if now is None else float(now)
        self.audit.append(doc.approved_by, "legal_document_approved",
                          doc.project, {"document_id": document_id,
                                        "version": doc.version},
                          now=doc.approved_at)
        return Decision(ALLOW, [
            f"{doc.project} {doc.doc_type} v{doc.version} approved"])

    def publish_document(self, document_id: str, *, actor_role: str,
                         owner_approval_ref: str, actor: str = "",
                         now: Optional[float] = None) -> Decision:
        """Publish sirf OWNER, owner approval ref ke saath.

        Bina OWNER approval publish BLOCK. Purana published version
        SUPERSEDED hota hai, record barkarar rehta hai.
        """
        doc = self._documents.get(document_id)
        if doc is None:
            return Decision(BLOCK, ["document mila nahi"])
        if _role(actor_role) != OWNER:
            return Decision(BLOCK, [
                "legal document publish sirf OWNER kar sakta hai — "
                "bina OWNER approval publish BLOCK"])
        if not (owner_approval_ref or "").strip():
            return Decision(BLOCK, [
                "owner approval ref khali hai, publish BLOCK"])
        if doc.status != APPROVED:
            return Decision(BLOCK, [
                f"document {doc.status} hai, publish sirf approved "
                "version hota hai"])
        at = time.time() if now is None else float(now)
        for old in self.documents(doc.project, doc.doc_type):
            if old.status == PUBLISHED:
                old.status = SUPERSEDED
                old.superseded_at = at
        doc.status = PUBLISHED
        doc.published_by = actor or OWNER
        doc.owner_approval_ref = owner_approval_ref.strip()
        doc.published_at = at
        self.audit.append(doc.published_by, "legal_document_published",
                          doc.project, {"document_id": document_id,
                                        "version": doc.version}, now=at)
        return Decision(ALLOW, [
            f"{doc.project} {doc.doc_type} v{doc.version} published, "
            "purana version record barkarar"])

    # ------------------------------------------------------------ consent
    def record_consent(self, customer_id: str, project: str,
                       kind: str, granted: bool, *, source: str,
                       now: Optional[float] = None) -> Decision:
        project = _project(project)
        kind = (kind or "").strip().lower()
        if project not in PRODUCTS or not (customer_id or "").strip():
            return Decision(BLOCK, ["project / customer sahi nahi"])
        if kind not in CONSENT_KINDS:
            return Decision(BLOCK, [f"unknown consent kind {kind!r}"])
        if not (source or "").strip():
            return Decision(BLOCK, [
                "consent saboot ke liye source lazmi hai "
                "(kahan, kab haan/mana kaha)"])
        at = time.time() if now is None else float(now)
        event = ConsentEvent(customer_id.strip(), project, kind,
                             bool(granted), source.strip(), at)
        self._consent_events.append(event)
        self._consent_state[(event.customer_id, project, kind)] = \
            bool(granted)
        note = ""
        if kind == MARKETING and self.notifications is not None:
            if granted:
                self.notifications.set_consent(
                    event.customer_id, project, True)
            else:
                stopped = self.notifications.opt_out(
                    event.customer_id, project, now=at)
                note = "; " + "; ".join(stopped.reasons)
        self.audit.append(event.customer_id, f"consent_{kind}",
                          project, {"granted": bool(granted),
                                    "source": event.source}, now=at)
        return Decision(ALLOW, [
            f"{project} {kind} consent "
            f"{'darj' if granted else 'wapas liya'}{note}"])

    def consent_state(self, customer_id: str, project: str,
                      kind: str) -> Optional[bool]:
        return self._consent_state.get(
            ((customer_id or "").strip(), _project(project),
             (kind or "").strip().lower()))

    def can_contact(self, customer_id: str, project: str,
                    kind: str) -> bool:
        """Marketing sirf saaf haan par; transactional mana karne
        par band, warna order/seva wala sandesh ja sakta hai.
        Ek kism ka consent doosri kism ko nahi kholta."""
        state = self.consent_state(customer_id, project, kind)
        if (kind or "").strip().lower() == MARKETING:
            return state is True
        return state is not False

    def consent_history(self, customer_id: str,
                        project: Optional[str] = None) -> list:
        rows = [e for e in self._consent_events
                if e.customer_id == (customer_id or "").strip()]
        if project is not None:
            rows = [e for e in rows if e.project == _project(project)]
        return list(rows)

    # ---------------------------------------------------------- retention
    def register_data_record(self, record_id: str, project: str,
                             category: str, *, customer_id: str = "",
                             retention_days: int,
                             created_at: Optional[float] = None,
                             legal_hold: bool = False,
                             hold_ref: str = "") -> tuple:
        project = _project(project)
        if project not in PRODUCTS:
            return Decision(BLOCK, [f"unknown project {project!r}"]), None
        if not (record_id or "").strip() \
                or not (category or "").strip():
            return Decision(BLOCK, ["record id / category khali hai"])
        if record_id in self._data_records:
            return Decision(BLOCK, ["record id pehle se hai"]), None
        if not isinstance(retention_days, int) or retention_days <= 0:
            return Decision(BLOCK, [
                "retention din sahi number lazmi hai"]), None
        if legal_hold and not (hold_ref or "").strip():
            return Decision(BLOCK, [
                "legal hold ke liye hold ref lazmi hai"]), None
        rec = DataRecord(
            record_id=record_id.strip(), project=project,
            category=category.strip().lower(),
            customer_id=(customer_id or "").strip(),
            created_at=time.time() if created_at is None
            else float(created_at),
            retention_days=retention_days, legal_hold=bool(legal_hold),
            hold_ref=(hold_ref or "").strip())
        self._data_records[rec.record_id] = rec
        return Decision(ALLOW, [
            f"{project} data record {rec.record_id} darj, "
            f"retention {retention_days} din"]), rec

    def retention_due(self, *, now: Optional[float] = None,
                      project: Optional[str] = None) -> dict:
        """Samay poora: delete/review list; legal hold wale alag."""
        at = time.time() if now is None else float(now)
        due, held = [], []
        for rec in self._data_records.values():
            if rec.status != "active" or rec.expires_at > at:
                continue
            if project is not None and rec.project != _project(project):
                continue
            (held if rec.legal_hold else due).append(rec)
        return {"delete_review": due, "legal_hold": held}

    def set_legal_hold(self, record_id: str, hold: bool, *,
                       actor_role: str, hold_ref: str = "",
                       actor: str = "",
                       now: Optional[float] = None) -> Decision:
        rec = self._data_records.get(record_id)
        if rec is None:
            return Decision(BLOCK, ["data record mila nahi"])
        if rec.status != "active":
            return Decision(BLOCK, ["record delete ho chuka hai"])
        if hold:
            if _role(actor_role) not in (OWNER, ADMIN):
                return Decision(BLOCK, [
                    "legal hold sirf OWNER/ADMIN laga sakta hai"])
            if not (hold_ref or "").strip():
                return Decision(BLOCK, ["hold ref khali hai"])
            rec.legal_hold, rec.hold_ref = True, hold_ref.strip()
        else:
            if _role(actor_role) != OWNER:
                return Decision(BLOCK, [
                    "legal hold sirf OWNER hata sakta hai"])
            rec.legal_hold, rec.hold_ref = False, ""
        self.audit.append(actor or _role(actor_role), "legal_hold",
                          rec.project, {"record_id": record_id,
                                        "hold": bool(hold)}, now=now)
        return Decision(ALLOW, [
            f"{record_id} legal hold {'laga' if hold else 'hata'}"])

    def delete_data_record(self, record_id: str, *, actor_role: str,
                           actor: str = "",
                           now: Optional[float] = None) -> Decision:
        rec = self._data_records.get(record_id)
        if rec is None:
            return Decision(BLOCK, ["data record mila nahi"])
        if _role(actor_role) not in (OWNER, ADMIN):
            return Decision(BLOCK, [
                "data delete sirf OWNER/ADMIN kar sakta hai"])
        if rec.status != "active":
            return Decision(BLOCK, ["record pehle se delete hai"])
        if rec.legal_hold:
            return Decision(BLOCK, [
                "legal hold laga hai, delete BLOCK — pehle OWNER "
                "hold hataye"])
        at = time.time() if now is None else float(now)
        if rec.expires_at > at:
            return Decision(BLOCK, [
                "retention samay poora nahi hua, delete BLOCK"])
        rec.status = "deleted"
        rec.deleted_by = actor or _role(actor_role)
        rec.deleted_at = at
        self.audit.append(rec.deleted_by, "data_record_deleted",
                          rec.project, {"record_id": record_id}, now=at)
        return Decision(ALLOW, [
            f"{record_id} delete darj, tombstone record barkarar"])

    # ----------------------------------------------------------- incident
    def report_incident(self, project: str, severity: str, title: str,
                        detail: str = "", *, reported_by: str = "",
                        now: Optional[float] = None) -> tuple:
        project = _project(project)
        severity = (severity or "").strip().lower()
        if project not in PRODUCTS:
            return Decision(BLOCK, [f"unknown project {project!r}"]), None
        if severity not in SEVERITIES:
            return Decision(BLOCK, [f"unknown severity {severity!r}"]), None
        if not (title or "").strip():
            return Decision(BLOCK, ["incident title khali hai"]), None
        bad = secret_reason(title) or secret_reason(detail)
        if bad:
            return Decision(BLOCK, [
                f"incident BLOCK: {bad} — secret kabhi record "
                "nahi hota"]), None
        at = time.time() if now is None else float(now)
        self._incident_seq += 1
        incident = Incident(
            incident_id=f"INC-{self._incident_seq:06d}", project=project,
            severity=severity, title=title.strip(),
            detail=(detail or "").strip(), reported_by=reported_by,
            reported_at=at, updated_at=at)
        self._incidents[incident.incident_id] = incident
        self.audit.append(reported_by or "system", "incident_reported",
                          project, {"incident_id": incident.incident_id,
                                    "severity": severity}, now=at)
        return Decision(ALLOW, [
            f"{project} incident {incident.incident_id} "
            f"({severity}) darj"]), incident

    def update_incident(self, incident_id: str, status: str, *,
                        resolution: str = "", actor: str = "",
                        now: Optional[float] = None) -> Decision:
        incident = self._incidents.get(incident_id)
        if incident is None:
            return Decision(BLOCK, ["incident mila nahi"])
        status = (status or "").strip().lower()
        if status not in _INCIDENT_NEXT.get(incident.status, ()):
            return Decision(BLOCK, [
                f"incident {incident.status} se {status or '?'} "
                "nahi ja sakta"])
        if status == INCIDENT_RESOLVED \
                and not (resolution or "").strip():
            return Decision(BLOCK, [
                "resolved ke liye resolution note lazmi hai"])
        bad = secret_reason(resolution)
        if bad:
            return Decision(BLOCK, [f"incident BLOCK: {bad}"])
        at = time.time() if now is None else float(now)
        incident.status = status
        incident.updated_at = at
        if resolution:
            incident.resolution = resolution.strip()
        self.audit.append(actor or "system", "incident_updated",
                          incident.project,
                          {"incident_id": incident_id, "status": status},
                          now=at)
        return Decision(ALLOW, [f"{incident_id} ab {status}"])

    def incidents(self, project: Optional[str] = None,
                  status: Optional[str] = None) -> list:
        rows = list(self._incidents.values())
        if project is not None:
            rows = [i for i in rows if i.project == _project(project)]
        if status:
            rows = [i for i in rows
                    if i.status == status.strip().lower()]
        return rows

    # ---------------------------------------------------- Bot desh anumati
    def record_country_approval(self, country: str, kind: str, *,
                                ref: str, expires_at: float,
                                actor_role: str, actor: str = "",
                                now: Optional[float] = None) -> Decision:
        """Ek desh, ek kism ka approval — alag record.

        Legal / broker likhit / owner teeno alag-alag darj hote
        hain; ek record doosre ko nahi kholta aur ek desh ka
        approval worldwide nahi hota.
        """
        country = (country or "").strip().upper()
        kind = (kind or "").strip().lower()
        if country not in _ISO_ALPHA2:
            return Decision(BLOCK, [f"unknown country {country!r}"])
        if kind not in APPROVAL_KINDS:
            return Decision(BLOCK, [f"unknown approval kind {kind!r}"])
        if _role(actor_role) not in (OWNER, ADMIN):
            return Decision(BLOCK, [
                "desh anumati record sirf OWNER/ADMIN kar sakta hai"])
        if kind == APPROVAL_OWNER and _role(actor_role) != OWNER:
            return Decision(BLOCK, [
                "owner approval sirf OWNER khud record karega"])
        if not (ref or "").strip():
            return Decision(BLOCK, [
                "approval ka likhit saboot ref khali hai"])
        at = time.time() if now is None else float(now)
        if not expires_at or float(expires_at) <= at:
            return Decision(BLOCK, [
                "approval expiry samay aage ka lazmi hai"])
        record = CountryApproval(
            country=country, kind=kind, ref=ref.strip(),
            recorded_by=actor or _role(actor_role), recorded_at=at,
            expires_at=float(expires_at))
        self._approvals[(country, kind)] = record
        self.audit.append(record.recorded_by, "country_approval",
                          BOT, {"country": country, "kind": kind}, now=at)
        return Decision(ALLOW, [
            f"Bot {country} {kind} approval darj (sirf {country} "
            "ke liye, worldwide nahi)"])

    def revoke_country_approval(self, country: str, kind: str, *,
                                actor_role: str, actor: str = "",
                                now: Optional[float] = None) -> Decision:
        country = (country or "").strip().upper()
        kind = (kind or "").strip().lower()
        record = self._approvals.get((country, kind))
        if record is None:
            return Decision(BLOCK, ["approval record mila nahi"])
        if _role(actor_role) != OWNER:
            return Decision(BLOCK, [
                "desh anumati radd sirf OWNER kar sakta hai"])
        at = time.time() if now is None else float(now)
        record.revoked = True
        record.revoked_by = actor or OWNER
        record.revoked_at = at
        self.audit.append(record.revoked_by, "country_approval_revoked",
                          BOT, {"country": country, "kind": kind}, now=at)
        return Decision(ALLOW, [
            f"Bot {country} {kind} approval radd, desh band"])

    def bot_country_status(self, country: str, *,
                           now: Optional[float] = None) -> Decision:
        """Desh anumati ka faisla. India hamesha BLOCK is register
        se; LIVE is module se kabhi nahi khulta (alag gate)."""
        country = (country or "").strip().upper()
        at = time.time() if now is None else float(now)
        if country not in _ISO_ALPHA2:
            return Decision(BLOCK, [f"unknown country {country!r}"])
        if country == "IN":
            return Decision(BLOCK, [
                "Bot India band hai — paper OFF, LIVE OFF barkarar; "
                "permission + broker likhit manzoori ke baad bhi "
                "India is register se nahi khulta"])
        missing = []
        for kind in APPROVAL_KINDS:
            record = self._approvals.get((country, kind))
            if record is None:
                missing.append(f"{kind} approval nahi hai")
            elif record.revoked:
                missing.append(f"{kind} approval radd hai")
            elif record.expires_at <= at:
                missing.append(f"{kind} approval expire ho gaya")
        if missing:
            return Decision(BLOCK, [
                f"Bot {country} band: " + "; ".join(missing)])
        return Decision(ALLOW, [
            f"Bot {country} anumati saboot poora (legal + broker "
            "likhit + owner); LIVE phir bhi alag gate se, is "
            "register se nahi khulta"])

    def bot_live_status(self, country: str, *,
                        now: Optional[float] = None) -> Decision:
        status = self.bot_country_status(country, now=now)
        if not status.allowed:
            return status
        return Decision(DISABLED, [
            "LIVE DISABLED: anumati saboot poora hai lekin LIVE "
            "kholna alag gate aur owner ke alag faisle se hoga"])

    # ------------------------------------------------------------- report
    def summary(self, *, now: Optional[float] = None) -> dict:
        at = time.time() if now is None else float(now)
        out = {}
        for project in PRODUCTS:
            docs = self.documents(project)
            out[project] = {
                "documents_published": sum(
                    1 for d in docs if d.status == PUBLISHED),
                "documents_total": len(docs),
                "incidents_open": sum(
                    1 for i in self.incidents(project)
                    if i.status in (INCIDENT_OPEN,
                                    INCIDENT_INVESTIGATING)),
                "retention_due": len(self.retention_due(
                    now=at, project=project)["delete_review"]),
                "legal_hold": len(self.retention_due(
                    now=at, project=project)["legal_hold"]),
            }
        countries = sorted({c for c, _ in self._approvals})
        out["bot_countries"] = {
            c: self.bot_country_status(c, now=at).status
            for c in countries}
        out["bot_india"] = self.bot_country_status("IN", now=at).status
        out["audit_entries"] = len(self.audit.entries())
        out["audit_chain_valid"] = self.audit.verify()
        return out

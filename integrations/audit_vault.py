"""Kabir — Audit Evidence Vault + Change Approval (Step 109).

ChatGPT Step 109 (solahva module, 13 Dec 2026 Blackboard).

Niyam jo code mein bandhe hain:
  * Har bade badlav ka saboot record: kya badla, kisne, kab,
    pehle ka hash, baad ka hash, manzoori kiski. Asal file/text
    yahan store nahi hota, sirf SHA-256 hash aur saboot ka
    hawala (report/file naam) record hota hai.
  * Badlav bina OWNER manzoori LIVE nahi hota: manzoori sirf
    OWNER de sakta hai, manzoori ka hawala (ref) lazmi hai.
    ADMIN/DEVELOPER/SUPPORT/AUDITOR/CUSTOMER manzoori nahi de
    sakte — koshish BLOCK aur audit mein darj.
  * Version record mein chaar sthiti BILKUL ALAG hain:
    CODED -> TESTED -> DEPLOYED -> LIVE_VERIFIED. Ek sthiti se
    dusri ka daava nahi hota: CODED ka matlab TESTED nahi,
    TESTED ka matlab DEPLOYED nahi, DEPLOYED ka matlab LIVE
    VERIFIED nahi. Kadam chhodkar aage badhna BLOCK hai.
  * TESTED tabhi jab test ginati darj ho aur fail 0 ho.
    DEPLOYED tabhi jab OWNER manzoori ka hawala ho.
    LIVE_VERIFIED tabhi jab Kabir (OWNER) ka sign-off record
    usi version ke liye pehle se darj ho aur jaanch saboot ka
    hawala diya jaye.
  * Owner sign-off: Kabir ki haan bina koi cheez live ghoshit
    nahi hoti. declare_live() sign-off aur LIVE_VERIFIED
    dono ke bina BLOCK hai.
  * KGF, HUB, BOT ke record alag — ek project ka badlav,
    version ya sign-off doosre project mein nahi judta.
  * Audit chain compliance wali hash-chain hai (append-only):
    har karwai aur har BLOCK koshish darj hoti hai, beech ka
    record badla jaye to verify() pakad lega. Secret (password/
    OTP/token/api key jaisi cheez) kisi field mein record nahi
    hota — aate hi BLOCK, record hi nahi banta.
  * Duplicate id: wahi detail dobara aaye to purana record hi
    jawab hai (idempotent); alag detail par BLOCK.

Koi network nahi, koi secret nahi, koi deploy nahi, LIVE nahi.
Standard library only. Ye in-memory khaaka hai; asal database/
server/version-control jod alag phase hai, Kabir ki haan ke baad.
"""
from __future__ import annotations

import hashlib
import re
import time
from dataclasses import dataclass, field
from typing import Optional

try:  # package ke andar se bhi, seedha file se bhi chal sake
    from .core import ALLOW, BLOCK, Decision
    from .country_access import BOT, HUB, KGF, PRODUCTS
    from .compliance import AuditLog, secret_reason
except ImportError:  # pragma: no cover
    from core import ALLOW, BLOCK, Decision
    from country_access import BOT, HUB, KGF, PRODUCTS
    from compliance import AuditLog, secret_reason

OWNER = "OWNER"
ADMIN = "ADMIN"
SUPPORT = "SUPPORT"
DEVELOPER = "DEVELOPER"
AUDITOR = "AUDITOR"
CUSTOMER = "CUSTOMER"
ROLES = (OWNER, ADMIN, SUPPORT, DEVELOPER, AUDITOR, CUSTOMER)
# Badlav prastav rakhne wale role; manzoori sirf OWNER.
PROPOSE_ROLES = (OWNER, ADMIN, DEVELOPER)

COMPONENTS = ("code", "website", "app", "config", "content",
              "legal", "payment", "i18n", "media", "other")

# Badlav sthiti.
CHANGE_PROPOSED = "proposed"
CHANGE_APPROVED = "approved"
CHANGE_REJECTED = "rejected"
CHANGE_APPLIED = "applied"
CHANGE_STATUSES = (CHANGE_PROPOSED, CHANGE_APPROVED,
                   CHANGE_REJECTED, CHANGE_APPLIED)
_CHANGE_NEXT = {
    CHANGE_PROPOSED: (CHANGE_APPROVED, CHANGE_REJECTED),
    CHANGE_APPROVED: (CHANGE_APPLIED,),
    CHANGE_REJECTED: (),
    CHANGE_APPLIED: (),
}

# Version sthiti — chaaron alag, kram bandha, kadam chhodna BLOCK.
CODED = "coded"
TESTED = "tested"
DEPLOYED = "deployed"
LIVE_VERIFIED = "live_verified"
STAGES = (CODED, TESTED, DEPLOYED, LIVE_VERIFIED)

_HASH_RE = re.compile(r"^[0-9a-f]{64}$")


def _project(value: str) -> str:
    return (value or "").strip().upper()


def _role(value: str) -> str:
    return (value or "").strip().upper()


def _text(value) -> str:
    return str(value or "").strip()


def _is_hash(value: str) -> bool:
    return bool(_HASH_RE.match((value or "").strip().lower()))


def content_hash(text: str) -> str:
    """Saboot ke liye SHA-256 hash banane ka chhota madadgaar."""
    return hashlib.sha256((text or "").encode("utf-8")).hexdigest()


@dataclass
class ChangeRecord:
    change_id: str
    project: str
    component: str
    title: str
    actor: str
    actor_role: str
    created_at: float
    before_hash: str
    after_hash: str
    status: str = CHANGE_PROPOSED
    approved_by: str = ""
    approval_ref: str = ""
    decided_at: Optional[float] = None
    applied_at: Optional[float] = None
    evidence: list = field(default_factory=list)  # (ref, hash) jode

    def public(self) -> dict:
        return {
            "change_id": self.change_id, "project": self.project,
            "component": self.component, "title": self.title,
            "actor": self.actor, "actor_role": self.actor_role,
            "created_at": self.created_at,
            "before_hash": self.before_hash,
            "after_hash": self.after_hash, "status": self.status,
            "approved_by": self.approved_by,
            "approval_ref": self.approval_ref,
            "evidence": list(self.evidence),
        }


@dataclass
class VersionRecord:
    version_id: str
    project: str
    component: str
    version: str
    created_at: float
    stage: str = CODED
    change_ids: list = field(default_factory=list)
    test_pass: Optional[int] = None
    test_fail: Optional[int] = None
    test_evidence_ref: str = ""
    deploy_approval_ref: str = ""
    live_evidence_ref: str = ""
    stage_history: list = field(default_factory=list)  # (stage, at, ref)

    def reached(self, stage: str) -> bool:
        """Sirf wahi sthiti sach hai jo asal mein paar hui hai."""
        stage = _text(stage).lower()
        if stage not in STAGES:
            return False
        return STAGES.index(self.stage) >= STAGES.index(stage)

    def public(self) -> dict:
        return {
            "version_id": self.version_id, "project": self.project,
            "component": self.component, "version": self.version,
            "stage": self.stage, "change_ids": list(self.change_ids),
            "test_pass": self.test_pass, "test_fail": self.test_fail,
            "stage_history": list(self.stage_history),
        }


@dataclass
class SignOff:
    signoff_id: str
    project: str
    subject_id: str        # version_id ya change_id
    owner: str
    ref: str               # Kabir ki haan ka hawala (chat/tarikh)
    scope: str
    at: float

    def public(self) -> dict:
        return {"signoff_id": self.signoff_id,
                "project": self.project,
                "subject_id": self.subject_id, "owner": self.owner,
                "ref": self.ref, "scope": self.scope, "at": self.at}


class AuditVaultService:
    """Saboot tijori: badlav + version + owner sign-off, ek chain."""

    def __init__(self, audit: Optional[AuditLog] = None) -> None:
        self.audit = audit or AuditLog()
        self._changes: dict = {}
        self._versions: dict = {}
        self._signoffs: dict = {}

    # ---------------------------------------------------- madadgaar
    def _log(self, actor: str, action: str, project: str,
             detail: dict, now: Optional[float]) -> None:
        self.audit.append(actor or "system", action, project,
                          detail, now=now)

    def _blocked(self, actor: str, action: str, project: str,
                 reason: str, now: Optional[float]) -> Decision:
        # BLOCK koshish bhi saboot hai — audit mein darj, secret bina.
        self._log(actor, action + "_blocked", project,
                  {"reason": reason}, now)
        return Decision(BLOCK, [reason])

    def _check_common(self, project: str, actor: str,
                      texts: dict) -> str:
        if _project(project) not in PRODUCTS:
            return f"unknown project {project!r} BLOCK"
        if not _text(actor):
            return "actor khali hai BLOCK"
        bad = secret_reason(texts)
        if bad:
            return f"{bad} — secret kabhi record nahi hoga BLOCK"
        return ""

    # ------------------------------------------------------ badlav
    def propose_change(self, change_id: str, project: str,
                       component: str, title: str, *,
                       actor: str, actor_role: str,
                       before_hash: str, after_hash: str,
                       now: Optional[float] = None) -> tuple:
        at = time.time() if now is None else float(now)
        project = _project(project)
        component = _text(component).lower()
        role = _role(actor_role)
        before = _text(before_hash).lower()
        after = _text(after_hash).lower()
        err = self._check_common(project, actor, {
            "change_id": change_id, "title": title,
            "component": component})
        if not err and role not in PROPOSE_ROLES:
            err = f"badlav prastav sirf {PROPOSE_ROLES} rakh sakte hain, {role or 'khali'} BLOCK"
        if not err and component not in COMPONENTS:
            err = f"unknown component {component!r} BLOCK"
        if not err and not _text(change_id):
            err = "change_id khali hai BLOCK"
        if not err and not _text(title):
            err = "badlav ka varnan (title) khali hai BLOCK"
        if not err and not (_is_hash(before) and _is_hash(after)):
            err = "pehle/baad ka sahi SHA-256 hash lazmi hai BLOCK"
        if not err and before == after:
            err = "pehle aur baad ka hash ek hai — koi badlav nahi BLOCK"
        if err:
            return self._blocked(actor, "change_propose", project,
                                 err, at), None
        old = self._changes.get(_text(change_id))
        if old is not None:
            if (old.project == project and old.component == component
                    and old.title == _text(title)
                    and old.before_hash == before
                    and old.after_hash == after):
                return Decision(ALLOW, ["wahi badlav pehle se darj "
                                        "hai (idempotent)"]), old
            return self._blocked(
                actor, "change_propose", project,
                "change_id pehle se alag detail ke saath hai BLOCK",
                at), None
        rec = ChangeRecord(
            change_id=_text(change_id), project=project,
            component=component, title=_text(title),
            actor=_text(actor), actor_role=role, created_at=at,
            before_hash=before, after_hash=after)
        self._changes[rec.change_id] = rec
        self._log(actor, "change_proposed", project,
                  {"change_id": rec.change_id, "component": component,
                   "before_hash": before, "after_hash": after}, at)
        return Decision(ALLOW, [f"badlav {rec.change_id} prastavit "
                                "darj; manzoori OWNER ki lagegi"]), rec

    def _decide_change(self, change_id: str, target: str, *,
                       actor: str, actor_role: str,
                       approval_ref: str,
                       now: Optional[float]) -> Decision:
        at = time.time() if now is None else float(now)
        rec = self._changes.get(_text(change_id))
        project = rec.project if rec else ""
        if rec is None:
            return self._blocked(actor, "change_decide", project,
                                 "badlav record nahi mila BLOCK", at)
        err = secret_reason({"approval_ref": approval_ref})
        if not err and _role(actor_role) != OWNER:
            err = ("badlav manzoori sirf OWNER (Kabir) de sakta hai; "
                   f"{_role(actor_role) or 'khali'} BLOCK — bina OWNER "
                   "manzoori badlav LIVE nahi hoga")
        if not err and not _text(approval_ref):
            err = "manzoori ka hawala (approval_ref) lazmi hai BLOCK"
        if not err and target not in _CHANGE_NEXT[rec.status]:
            err = (f"badlav sthiti {rec.status} se {target} nahi ja "
                   "sakti BLOCK")
        if err:
            return self._blocked(actor, "change_decide", project,
                                 err, at)
        rec.status = target
        rec.approved_by = _text(actor)
        rec.approval_ref = _text(approval_ref)
        rec.decided_at = at
        self._log(actor, f"change_{target}", project,
                  {"change_id": rec.change_id,
                   "approval_ref": rec.approval_ref}, at)
        return Decision(ALLOW, [f"badlav {rec.change_id} {target} "
                                "OWNER manzoori se darj"])

    def approve_change(self, change_id: str, *, actor: str,
                       actor_role: str, approval_ref: str,
                       now: Optional[float] = None) -> Decision:
        return self._decide_change(
            change_id, CHANGE_APPROVED, actor=actor,
            actor_role=actor_role, approval_ref=approval_ref, now=now)

    def reject_change(self, change_id: str, *, actor: str,
                      actor_role: str, approval_ref: str,
                      now: Optional[float] = None) -> Decision:
        return self._decide_change(
            change_id, CHANGE_REJECTED, actor=actor,
            actor_role=actor_role, approval_ref=approval_ref, now=now)

    def mark_change_applied(self, change_id: str, *, actor: str,
                            actor_role: str,
                            now: Optional[float] = None) -> Decision:
        """Lagaya gaya — sirf OWNER-manzoor badlav par hi."""
        at = time.time() if now is None else float(now)
        rec = self._changes.get(_text(change_id))
        project = rec.project if rec else ""
        if rec is None:
            return self._blocked(actor, "change_apply", project,
                                 "badlav record nahi mila BLOCK", at)
        if rec.status != CHANGE_APPROVED:
            return self._blocked(
                actor, "change_apply", project,
                f"badlav {rec.status} hai; bina OWNER manzoori "
                "lagaya nahi ja sakta BLOCK", at)
        if _role(actor_role) not in PROPOSE_ROLES:
            return self._blocked(
                actor, "change_apply", project,
                "badlav lagana sirf OWNER/ADMIN/DEVELOPER BLOCK", at)
        rec.status = CHANGE_APPLIED
        rec.applied_at = at
        self._log(actor, "change_applied", project,
                  {"change_id": rec.change_id,
                   "after_hash": rec.after_hash}, at)
        return Decision(ALLOW, [f"badlav {rec.change_id} lagaya "
                                "gaya darj (LIVE daava alag hai)"])

    def attach_evidence(self, change_id: str, evidence_ref: str,
                        evidence_hash: str, *, actor: str,
                        actor_role: str,
                        now: Optional[float] = None) -> Decision:
        at = time.time() if now is None else float(now)
        rec = self._changes.get(_text(change_id))
        project = rec.project if rec else ""
        if rec is None:
            return self._blocked(actor, "evidence_attach", project,
                                 "badlav record nahi mila BLOCK", at)
        err = secret_reason({"evidence_ref": evidence_ref})
        if not err and _role(actor_role) not in PROPOSE_ROLES + (AUDITOR,):
            err = "saboot sirf OWNER/ADMIN/DEVELOPER/AUDITOR jod sakte hain BLOCK"
        if not err and not _text(evidence_ref):
            err = "saboot ka hawala khali hai BLOCK"
        if not err and not _is_hash(_text(evidence_hash).lower()):
            err = "saboot ka sahi SHA-256 hash lazmi hai BLOCK"
        if err:
            return self._blocked(actor, "evidence_attach", project,
                                 err, at)
        item = (_text(evidence_ref), _text(evidence_hash).lower())
        if item not in rec.evidence:
            rec.evidence.append(item)
        self._log(actor, "evidence_attached", project,
                  {"change_id": rec.change_id,
                   "evidence_ref": item[0],
                   "evidence_hash": item[1]}, at)
        return Decision(ALLOW, [f"saboot {item[0]} badlav "
                                f"{rec.change_id} se juda"])

    def change(self, change_id: str) -> Optional[ChangeRecord]:
        return self._changes.get(_text(change_id))

    def changes(self, project: Optional[str] = None) -> list:
        rows = list(self._changes.values())
        if project is not None:
            rows = [r for r in rows if r.project == _project(project)]
        return rows

    # ------------------------------------------------------ version
    def register_version(self, version_id: str, project: str,
                         component: str, version: str, *,
                         actor: str, actor_role: str,
                         change_ids: Optional[list] = None,
                         now: Optional[float] = None) -> tuple:
        at = time.time() if now is None else float(now)
        project = _project(project)
        component = _text(component).lower()
        role = _role(actor_role)
        ids = [_text(c) for c in (change_ids or []) if _text(c)]
        err = self._check_common(project, actor, {
            "version_id": version_id, "version": version})
        if not err and role not in PROPOSE_ROLES:
            err = f"version darj sirf {PROPOSE_ROLES} BLOCK"
        if not err and component not in COMPONENTS:
            err = f"unknown component {component!r} BLOCK"
        if not err and (not _text(version_id) or not _text(version)):
            err = "version_id/version khali hai BLOCK"
        if not err:
            for cid in ids:
                rec = self._changes.get(cid)
                if rec is None:
                    err = f"badlav {cid} record mein nahi BLOCK"
                    break
                if rec.project != project:
                    err = (f"badlav {cid} {rec.project} ka hai, "
                           f"{project} version mein nahi judega BLOCK")
                    break
        if err:
            return self._blocked(actor, "version_register", project,
                                 err, at), None
        old = self._versions.get(_text(version_id))
        if old is not None:
            if (old.project == project and old.component == component
                    and old.version == _text(version)
                    and old.change_ids == ids):
                return Decision(ALLOW, ["wahi version pehle se darj "
                                        "hai (idempotent)"]), old
            return self._blocked(
                actor, "version_register", project,
                "version_id pehle se alag detail ke saath hai BLOCK",
                at), None
        rec = VersionRecord(
            version_id=_text(version_id), project=project,
            component=component, version=_text(version),
            created_at=at, change_ids=ids,
            stage_history=[(CODED, at, "register")])
        self._versions[rec.version_id] = rec
        self._log(actor, "version_registered", project,
                  {"version_id": rec.version_id, "version": rec.version,
                   "stage": CODED, "change_ids": ids}, at)
        return Decision(ALLOW, [f"version {rec.version} CODED darj; "
                                "TESTED/DEPLOYED/LIVE daava abhi nahi"]), rec

    def advance_version(self, version_id: str, stage: str, *,
                        actor: str, actor_role: str,
                        evidence_ref: str = "",
                        test_pass: Optional[int] = None,
                        test_fail: Optional[int] = None,
                        approval_ref: str = "",
                        now: Optional[float] = None) -> Decision:
        """Ek kadam aage — shartein poori hon tabhi, warna BLOCK."""
        at = time.time() if now is None else float(now)
        rec = self._versions.get(_text(version_id))
        project = rec.project if rec else ""
        stage = _text(stage).lower()
        if rec is None:
            return self._blocked(actor, "version_advance", project,
                                 "version record nahi mila BLOCK", at)
        err = secret_reason({"evidence_ref": evidence_ref,
                             "approval_ref": approval_ref})
        if not err and stage not in STAGES:
            err = f"unknown sthiti {stage!r} BLOCK"
        if not err:
            cur = STAGES.index(rec.stage)
            nxt = STAGES.index(stage)
            if nxt != cur + 1:
                err = (f"sthiti {rec.stage} se seedha {stage} nahi; "
                       "kram CODED->TESTED->DEPLOYED->LIVE_VERIFIED "
                       "hai, kadam chhodna/ulta BLOCK")
        if not err and _role(actor_role) not in PROPOSE_ROLES:
            err = "version sthiti sirf OWNER/ADMIN/DEVELOPER badha sakte hain BLOCK"
        if not err and stage == TESTED:
            if test_pass is None or test_fail is None:
                err = "TESTED ke liye test pass/fail ginati lazmi hai BLOCK"
            elif int(test_pass) <= 0 or int(test_fail) != 0:
                err = (f"test pass={test_pass} fail={test_fail}; fail "
                       "0 aur pass kam se kam 1 bina TESTED BLOCK")
            elif not _text(evidence_ref):
                err = "TESTED ke liye test saboot ka hawala lazmi hai BLOCK"
        if not err and stage == DEPLOYED:
            if not _text(approval_ref):
                err = ("DEPLOYED ke liye OWNER manzoori ka hawala "
                       "lazmi hai BLOCK")
            elif not _text(evidence_ref):
                err = "DEPLOYED ke liye deploy saboot ka hawala lazmi hai BLOCK"
            else:
                unapproved = [cid for cid in rec.change_ids
                              if self._changes[cid].status
                              not in (CHANGE_APPROVED, CHANGE_APPLIED)]
                if unapproved:
                    err = (f"badlav {unapproved} OWNER-manzoor nahi; "
                           "bina manzoori deploy BLOCK")
        if not err and stage == LIVE_VERIFIED:
            if self.signoff_for(rec.version_id, project) is None:
                err = ("Kabir (OWNER) ka sign-off is version ke liye "
                       "darj nahi; bina haan LIVE VERIFIED BLOCK")
            elif not _text(evidence_ref):
                err = ("LIVE VERIFIED ke liye asal jaanch saboot ka "
                       "hawala lazmi hai BLOCK")
        if err:
            return self._blocked(actor, "version_advance", project,
                                 err, at)
        rec.stage = stage
        if stage == TESTED:
            rec.test_pass = int(test_pass)
            rec.test_fail = int(test_fail)
            rec.test_evidence_ref = _text(evidence_ref)
        elif stage == DEPLOYED:
            rec.deploy_approval_ref = _text(approval_ref)
        elif stage == LIVE_VERIFIED:
            rec.live_evidence_ref = _text(evidence_ref)
        rec.stage_history.append((stage, at, _text(evidence_ref)))
        self._log(actor, "version_advanced", project,
                  {"version_id": rec.version_id, "stage": stage,
                   "evidence_ref": _text(evidence_ref),
                   "test_pass": rec.test_pass,
                   "test_fail": rec.test_fail}, at)
        return Decision(ALLOW, [f"version {rec.version} ab {stage} "
                                "darj; isse aage ka daava nahi"])

    def version(self, version_id: str) -> Optional[VersionRecord]:
        return self._versions.get(_text(version_id))

    def versions(self, project: Optional[str] = None) -> list:
        rows = list(self._versions.values())
        if project is not None:
            rows = [r for r in rows if r.project == _project(project)]
        return rows

    def can_claim(self, version_id: str, stage: str) -> Decision:
        """Daava jaanch: sthiti asal mein paar hui ho tabhi ALLOW."""
        rec = self._versions.get(_text(version_id))
        stage = _text(stage).lower()
        if rec is None:
            return Decision(BLOCK, ["version record nahi mila BLOCK"])
        if stage not in STAGES:
            return Decision(BLOCK, [f"unknown sthiti {stage!r} BLOCK"])
        if rec.reached(stage):
            return Decision(ALLOW, [f"version {rec.version} {stage} "
                                    "saboot ke saath darj hai"])
        return Decision(BLOCK, [
            f"version {rec.version} abhi {rec.stage} hai; {stage} "
            "ka daava jhootha hoga BLOCK"])

    # ------------------------------------------------- owner sign-off
    def record_signoff(self, signoff_id: str, project: str,
                       subject_id: str, *, actor: str,
                       actor_role: str, ref: str, scope: str = "",
                       now: Optional[float] = None) -> tuple:
        """Kabir ki haan ka record — sirf OWNER, hawala lazmi."""
        at = time.time() if now is None else float(now)
        project = _project(project)
        err = self._check_common(project, actor, {
            "signoff_id": signoff_id, "subject_id": subject_id,
            "ref": ref, "scope": scope})
        if not err and _role(actor_role) != OWNER:
            err = ("sign-off sirf OWNER (Kabir) ka hota hai; "
                   f"{_role(actor_role) or 'khali'} BLOCK")
        if not err and (not _text(signoff_id)
                        or not _text(subject_id) or not _text(ref)):
            err = "signoff_id/subject/ref khali hai BLOCK"
        if not err:
            subject = (self._versions.get(_text(subject_id))
                       or self._changes.get(_text(subject_id)))
            if subject is None:
                err = f"subject {_text(subject_id)} record mein nahi BLOCK"
            elif subject.project != project:
                err = (f"subject {subject.project} ka hai, {project} "
                       "sign-off mein nahi judega BLOCK")
        if err:
            return self._blocked(actor, "signoff_record", project,
                                 err, at), None
        old = self._signoffs.get(_text(signoff_id))
        if old is not None:
            if (old.project == project
                    and old.subject_id == _text(subject_id)
                    and old.ref == _text(ref)):
                return Decision(ALLOW, ["wahi sign-off pehle se darj "
                                        "hai (idempotent)"]), old
            return self._blocked(
                actor, "signoff_record", project,
                "signoff_id pehle se alag detail ke saath hai BLOCK",
                at), None
        rec = SignOff(signoff_id=_text(signoff_id), project=project,
                      subject_id=_text(subject_id), owner=_text(actor),
                      ref=_text(ref), scope=_text(scope), at=at)
        self._signoffs[rec.signoff_id] = rec
        self._log(actor, "owner_signoff", project,
                  {"signoff_id": rec.signoff_id,
                   "subject_id": rec.subject_id, "ref": rec.ref}, at)
        return Decision(ALLOW, [f"Kabir sign-off {rec.signoff_id} "
                                f"{rec.subject_id} ke liye darj"]), rec

    def signoff_for(self, subject_id: str,
                    project: Optional[str] = None) -> Optional[SignOff]:
        for rec in self._signoffs.values():
            if rec.subject_id == _text(subject_id) and (
                    project is None
                    or rec.project == _project(project)):
                return rec
        return None

    def declare_live(self, version_id: str, *, actor: str,
                     actor_role: str,
                     now: Optional[float] = None) -> Decision:
        """Live ghoshna: LIVE_VERIFIED + Kabir sign-off, dono lazmi."""
        at = time.time() if now is None else float(now)
        rec = self._versions.get(_text(version_id))
        project = rec.project if rec else ""
        if rec is None:
            return self._blocked(actor, "live_declare", project,
                                 "version record nahi mila BLOCK", at)
        if rec.stage != LIVE_VERIFIED:
            return self._blocked(
                actor, "live_declare", project,
                f"version abhi {rec.stage} hai; LIVE_VERIFIED bina "
                "live ghoshna BLOCK", at)
        if self.signoff_for(rec.version_id, project) is None:
            return self._blocked(
                actor, "live_declare", project,
                "Kabir ki haan (sign-off) darj nahi; live ghoshna "
                "BLOCK", at)
        self._log(actor, "live_declared", project,
                  {"version_id": rec.version_id,
                   "version": rec.version}, at)
        return Decision(ALLOW, [f"version {rec.version} live ghoshit "
                                "— sign-off aur jaanch saboot dono darj"])

    # ------------------------------------------------------- report
    def verify_chain(self) -> bool:
        """Audit hash-chain sahi hai ya nahi (badlaav pakda jayega)."""
        return self.audit.verify()

    def summary(self, project: Optional[str] = None) -> dict:
        """Asal ginati; zero hai to saaf zero, daava nahi."""
        changes = self.changes(project)
        versions = self.versions(project)
        signoffs = [s for s in self._signoffs.values()
                    if project is None
                    or s.project == _project(project)]
        return {
            "project": _project(project) if project else "ALL",
            "changes": len(changes),
            "changes_approved": sum(
                1 for c in changes
                if c.status in (CHANGE_APPROVED, CHANGE_APPLIED)),
            "changes_pending": sum(
                1 for c in changes if c.status == CHANGE_PROPOSED),
            "versions": len(versions),
            "versions_by_stage": {
                stage: sum(1 for v in versions if v.stage == stage)
                for stage in STAGES},
            "owner_signoffs": len(signoffs),
            "live_verified": sum(
                1 for v in versions if v.stage == LIVE_VERIFIED),
            "audit_entries": len(self.audit.entries(
                project if project else None)),
            "chain_ok": self.verify_chain(),
        }

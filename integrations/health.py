"""Kabir — Cloud Monitoring + Backup + Disaster Recovery + Health.

ChatGPT Step 108 (gyarahva module, 12 Dec 2026 Blackboard).

Niyam jo code mein bandhe hain:
  * Ye sirf health ka RECORD khaaka hai — asal network call yahan
    kabhi nahi hoti. Check ka result bahar se aata hai (checker,
    cron job ya haath ki jaanch) aur yahan darj hota hai.
  * Jhootha UP kabhi nahi: kabhi check na hua ho to sthiti
    UNKNOWN, purana check ho to bhi UNKNOWN. UP darj karne ke
    liye saboot lazmi hai — jawab samay (response_ms) aur source
    (kisne jaancha). HTTP 4xx/5xx ke saath UP BLOCK hai.
  * Lagatar DOWN par alert record khulta hai (default 2 lagatar
    DOWN), ek hi target par duplicate alert nahi banta, UP aane
    par alert band hota hai. UNKNOWN na DOWN ginata hai na
    lagatar-DOWN ginati reset karta hai — beech mein UNKNOWN aa
    jaye to bhi DOWN ki ginati barkarar rehti hai.
  * Har target ka check antaral Blackboard niyam se 4 se 6 ghante
    ke beech bandha hai; isse bahar ka antaral BLOCK. Agla check
    kab hai aur chhoota hua check (missed) — dono ka hisaab code
    deta hai, chhoote check par bhi alert record khulta hai.
  * Backup tab tak taiyaar NAHI mana jata jab tak restore test
    pass na ho. Backup record mein kya backup hua, kab, SHA-256
    hash aur size lazmi hai; restore test ka result, samay aur
    jaanchne wala alag darj hota hai. Purana backup (seema se
    zyada purana) bhi taiyaar nahi mana jata.
  * Disaster recovery plan record: kaunsi seva pehle uthegi
    (kram lazmi, duplicate BLOCK), RTO/RPO number, aakhri safal
    restore aur drill ka record. Asafal drill aakhri safal
    restore ko nahi badalta. Recovery taiyaar tabhi mani jati
    hai jab plan ho, backup restore-test-pass ho aur haal ki
    safal drill ho — warna sachchai se taiyaar nahi.
  * KGF, HUB, BOT teenon ke target, backup aur plan BILKUL ALAG
    hain; ek project ka record doosre mein dikhta/judta nahi.
  * Badlav sirf OWNER/ADMIN/DEVELOPER kar sakte hain; SUPPORT,
    AUDITOR, CUSTOMER ke liye BLOCK (padhna sab ke liye khula).
    Secret (password/OTP/token jaisi cheez) note ya label mein
    aate hi BLOCK, record banta hi nahi. Har badi karwai
    compliance wale append-only hash-chain audit mein darj hoti
    hai, secret ke bina.

Koi network nahi, koi secret nahi, koi asal server nahi, LIVE
nahi. Standard library only. Ye in-memory khaaka hai; asal
checker/server/cron jod alag phase ka kaam hai.
"""
from __future__ import annotations

import re
import time
from dataclasses import dataclass, field
from typing import Optional

try:  # package ke andar se bhi, seedha file se bhi chal sake
    from .compliance import AuditLog, secret_reason
    from .core import ALLOW, BLOCK, Decision
    from .country_access import BOT, HUB, KGF, PRODUCTS
except ImportError:  # pragma: no cover
    from compliance import AuditLog, secret_reason
    from core import ALLOW, BLOCK, Decision
    from country_access import BOT, HUB, KGF, PRODUCTS

# Roles (auth.py se mel; yahan sirf naam jaanchte hain).
OWNER = "OWNER"
ADMIN = "ADMIN"
SUPPORT = "SUPPORT"
DEVELOPER = "DEVELOPER"
AUDITOR = "AUDITOR"
CUSTOMER = "CUSTOMER"
WRITE_ROLES = (OWNER, ADMIN, DEVELOPER)

# Health sthiti — UNKNOWN matlab "pata nahi", UP kabhi nahi.
UP = "UP"
DOWN = "DOWN"
UNKNOWN = "UNKNOWN"
STATUSES = (UP, DOWN, UNKNOWN)

# Kya jaancha jata hai.
KIND_WEBSITE = "website"
KIND_APP = "app"
KIND_PAYMENT = "payment"
KIND_ENQUIRY_FORM = "enquiry_form"
TARGET_KINDS = (KIND_WEBSITE, KIND_APP, KIND_PAYMENT, KIND_ENQUIRY_FORM)

# Blackboard niyam: website/app/payment check har 4-6 ghante.
MIN_INTERVAL_HOURS = 4.0
MAX_INTERVAL_HOURS = 6.0
DEFAULT_INTERVAL_HOURS = 5.0
# Itne lagatar DOWN par alert khulega.
DOWN_ALERT_THRESHOLD = 2
# Chhoota check: due samay ke itni der baad alert.
MISSED_GRACE_SECONDS = 3600
# Backup itne din se purana ho to taiyaar nahi.
DEFAULT_BACKUP_MAX_AGE_DAYS = 7
# Safal restore drill itne din se purani ho to recovery taiyaar nahi.
DRILL_MAX_AGE_DAYS = 90

ALERT_DOWN = "down"
ALERT_MISSED = "missed"
ALERT_OPEN = "open"
ALERT_RESOLVED = "resolved"

RESTORE_PASS = "pass"
RESTORE_FAIL = "fail"

_SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


def _project(value) -> str:
    return (value or "").strip().upper()


def _now(now: Optional[float]) -> float:
    return time.time() if now is None else float(now)


def _role_block(actor_role: str, kaam: str) -> Optional[Decision]:
    if (actor_role or "").strip().upper() not in WRITE_ROLES:
        return Decision(BLOCK, [
            f"{kaam} BLOCK: sirf OWNER/ADMIN/DEVELOPER kar sakte "
            f"hain, role={actor_role!r}"])
    return None


# ------------------------------------------------------------ health target
@dataclass
class HealthTarget:
    target_id: str
    project: str
    kind: str
    name: str
    interval_seconds: float
    created_at: float
    active: bool = True
    last_status: str = UNKNOWN
    last_checked_at: Optional[float] = None
    last_response_ms: Optional[float] = None
    consecutive_down: int = 0


@dataclass
class HealthCheck:
    check_id: str
    target_id: str
    project: str
    kind: str
    status: str
    checked_at: float
    response_ms: Optional[float]
    http_status: Optional[int]
    source: str
    note: str = ""


@dataclass
class Alert:
    alert_id: str
    target_id: str
    project: str
    kind: str               # down / missed
    opened_at: float
    reason: str
    consecutive_down: int = 0
    status: str = ALERT_OPEN
    resolved_at: Optional[float] = None


# ------------------------------------------------------------------- backup
@dataclass
class BackupRecord:
    backup_id: str
    project: str
    what: str               # kya backup hua, maslan "database"
    created_at: float
    sha256: str
    size_bytes: int
    location_label: str = ""
    restore_tested_at: Optional[float] = None
    restore_test_result: Optional[str] = None   # pass / fail
    restore_tested_by: str = ""
    restore_note: str = ""


# --------------------------------------------------------- disaster recovery
@dataclass
class RecoveryPlan:
    project: str
    priority_services: list     # pehle kaunsi seva uthegi, kram se
    rto_seconds: float          # kitni der mein seva wapas
    rpo_seconds: float          # kitna purana data chalega
    updated_at: float
    updated_by: str = ""
    last_successful_restore_at: Optional[float] = None
    last_drill_at: Optional[float] = None
    last_drill_result: Optional[str] = None     # pass / fail


class HealthService:
    """Health record, backup record aur recovery plan ka khaaka.

    Asal check/backup/restore bahar hota hai; yahan sirf uska
    saboot darj hota hai aur sachchai wali sthiti nikalti hai.
    """

    def __init__(self, audit: Optional[AuditLog] = None,
                 down_threshold: int = DOWN_ALERT_THRESHOLD) -> None:
        self.audit = audit if audit is not None else AuditLog()
        self.down_threshold = max(1, int(down_threshold))
        self._targets: dict = {}
        self._checks: list = []
        self._alerts: list = []
        self._backups: dict = {}
        self._plans: dict = {}
        self._seq = {"target": 0, "check": 0, "alert": 0, "backup": 0}

    def _next_id(self, kism: str, prefix: str) -> str:
        self._seq[kism] += 1
        return f"{prefix}-{self._seq[kism]:04d}"

    # ------------------------------------------------------ target register
    def register_target(self, project: str, kind: str, name: str, *,
                        interval_hours: float = DEFAULT_INTERVAL_HOURS,
                        actor_role: str = "", actor: str = "",
                        now: Optional[float] = None) -> tuple:
        blocked = _role_block(actor_role, "health target register")
        if blocked:
            return blocked, None
        proj = _project(project)
        if proj not in PRODUCTS:
            return Decision(BLOCK, [
                f"project {project!r} pehchana nahi; "
                f"sirf {PRODUCTS}"]), None
        kism = (kind or "").strip().lower()
        if kism not in TARGET_KINDS:
            return Decision(BLOCK, [
                f"target kism {kind!r} pehchani nahi; "
                f"sirf {TARGET_KINDS}"]), None
        label = (name or "").strip()
        if not label:
            return Decision(BLOCK, ["target naam khali hai"]), None
        bad = secret_reason(label)
        if bad:
            return Decision(BLOCK, [f"target naam BLOCK: {bad}"]), None
        try:
            hours = float(interval_hours)
        except (TypeError, ValueError):
            return Decision(BLOCK, [
                "check antaral number nahi hai"]), None
        if not (MIN_INTERVAL_HOURS <= hours <= MAX_INTERVAL_HOURS):
            return Decision(BLOCK, [
                f"check antaral {hours} ghante BLOCK: Blackboard "
                f"niyam {MIN_INTERVAL_HOURS:g}-{MAX_INTERVAL_HOURS:g} "
                f"ghante hai"]), None
        for t in self._targets.values():
            if (t.project == proj and t.kind == kism
                    and t.name.lower() == label.lower()):
                return Decision(BLOCK, [
                    f"target pehle se hai: {t.target_id} "
                    f"({proj}/{kism}/{label})"]), None
        at = _now(now)
        target = HealthTarget(
            target_id=self._next_id("target", "TGT"), project=proj,
            kind=kism, name=label, interval_seconds=hours * 3600,
            created_at=at)
        self._targets[target.target_id] = target
        self.audit.append(actor or actor_role, "health_target_register",
                          proj, {"target_id": target.target_id,
                                 "kind": kism, "name": label,
                                 "interval_hours": hours}, now=at)
        return Decision(ALLOW, [
            f"target darj {target.target_id}: {proj} {kism} "
            f"'{label}', check har {hours:g} ghante"]), target

    def targets(self, project: Optional[str] = None) -> list:
        rows = list(self._targets.values())
        if project is not None:
            rows = [t for t in rows if t.project == _project(project)]
        return rows

    def _target(self, target_id: str) -> Optional[HealthTarget]:
        return self._targets.get((target_id or "").strip())

    # ---------------------------------------------------------- check darj
    def record_check(self, target_id: str, status: str, *,
                     response_ms: Optional[float] = None,
                     http_status: Optional[int] = None,
                     source: str = "", note: str = "",
                     actor_role: str = "", actor: str = "",
                     now: Optional[float] = None) -> tuple:
        blocked = _role_block(actor_role, "health check darj")
        if blocked:
            return blocked, None
        target = self._target(target_id)
        if target is None:
            return Decision(BLOCK, [
                f"target {target_id!r} mila nahi"]), None
        sthiti = (status or "").strip().upper()
        if sthiti not in STATUSES:
            return Decision(BLOCK, [
                f"sthiti {status!r} pehchani nahi; sirf {STATUSES}"]), None
        src = (source or "").strip()
        if not src:
            return Decision(BLOCK, [
                "check source khali hai: kisne jaancha, woh lazmi "
                "hai, bina saboot sthiti darj nahi"]), None
        bad = secret_reason(note) or secret_reason(src)
        if bad:
            return Decision(BLOCK, [f"check note BLOCK: {bad}"]), None
        ms = None
        if response_ms is not None:
            try:
                ms = float(response_ms)
            except (TypeError, ValueError):
                return Decision(BLOCK, [
                    "jawab samay number nahi hai"]), None
            if ms < 0:
                return Decision(BLOCK, [
                    "jawab samay negative nahi ho sakta"]), None
        http = None
        if http_status is not None:
            try:
                http = int(http_status)
            except (TypeError, ValueError):
                return Decision(BLOCK, [
                    "HTTP sthiti number nahi hai"]), None
        # Jhootha UP kabhi nahi: saboot ke bina UP darj hi nahi.
        if sthiti == UP:
            if ms is None:
                return Decision(BLOCK, [
                    "UP BLOCK: jawab samay (response_ms) ke bina "
                    "UP ka saboot nahi"]), None
            if http is not None and http >= 400:
                return Decision(BLOCK, [
                    f"UP BLOCK: HTTP {http} ke saath UP jhooth "
                    f"hoga"]), None
        at = _now(now)
        if (target.last_checked_at is not None
                and at < target.last_checked_at):
            return Decision(BLOCK, [
                "purana check naya banakar darj BLOCK: samay "
                "pichle check se peeche hai"]), None
        check = HealthCheck(
            check_id=self._next_id("check", "CHK"),
            target_id=target.target_id, project=target.project,
            kind=target.kind, status=sthiti, checked_at=at,
            response_ms=ms, http_status=http, source=src,
            note=(note or "").strip())
        self._checks.append(check)
        target.last_status = sthiti
        target.last_checked_at = at
        target.last_response_ms = ms
        wajah = [f"check darj {check.check_id}: {target.project} "
                 f"{target.kind} '{target.name}' = {sthiti}"]
        # Chhoota-check alert ab band: check aa gaya hai.
        self._resolve_alerts(target, ALERT_MISSED, at)
        if sthiti == DOWN:
            target.consecutive_down += 1
            if target.consecutive_down >= self.down_threshold:
                alert = self._open_alert(
                    target, ALERT_DOWN, at,
                    f"lagatar {target.consecutive_down} DOWN")
                alert.consecutive_down = target.consecutive_down
                wajah.append(
                    f"ALERT {alert.alert_id}: lagatar "
                    f"{target.consecutive_down} DOWN")
        elif sthiti == UP:
            target.consecutive_down = 0
            band = self._resolve_alerts(target, ALERT_DOWN, at)
            if band:
                wajah.append(f"DOWN alert band: {band}")
        # UNKNOWN: ginati na badhti hai, na reset hoti hai.
        self.audit.append(actor or actor_role, "health_check",
                          target.project,
                          {"target_id": target.target_id,
                           "status": sthiti,
                           "consecutive_down": target.consecutive_down},
                          now=at)
        return Decision(ALLOW, wajah), check

    def checks(self, target_id: Optional[str] = None) -> list:
        rows = list(self._checks)
        if target_id is not None:
            rows = [c for c in rows if c.target_id == target_id]
        return rows

    # --------------------------------------------------------------- alert
    def _open_alert(self, target: HealthTarget, kind: str, at: float,
                    reason: str) -> Alert:
        for a in self._alerts:
            if (a.target_id == target.target_id and a.kind == kind
                    and a.status == ALERT_OPEN):
                return a    # duplicate alert nahi, wahi khula hai
        alert = Alert(alert_id=self._next_id("alert", "ALR"),
                      target_id=target.target_id,
                      project=target.project, kind=kind,
                      opened_at=at, reason=reason,
                      consecutive_down=target.consecutive_down)
        self._alerts.append(alert)
        self.audit.append("system", "health_alert_open", target.project,
                          {"alert_id": alert.alert_id,
                           "target_id": target.target_id,
                           "kind": kind}, now=at)
        return alert

    def _resolve_alerts(self, target: HealthTarget, kind: str,
                        at: float) -> list:
        band = []
        for a in self._alerts:
            if (a.target_id == target.target_id and a.kind == kind
                    and a.status == ALERT_OPEN):
                a.status = ALERT_RESOLVED
                a.resolved_at = at
                band.append(a.alert_id)
                self.audit.append(
                    "system", "health_alert_resolved", target.project,
                    {"alert_id": a.alert_id,
                     "target_id": target.target_id, "kind": kind},
                    now=at)
        return band

    def alerts(self, project: Optional[str] = None,
               open_only: bool = False) -> list:
        rows = list(self._alerts)
        if project is not None:
            rows = [a for a in rows if a.project == _project(project)]
        if open_only:
            rows = [a for a in rows if a.status == ALERT_OPEN]
        return rows

    # ------------------------------------------------------- sthiti/saar
    def current_status(self, target_id: str,
                       now: Optional[float] = None) -> dict:
        """Sachchai wali sthiti: saboot na ho to UNKNOWN, UP nahi."""
        target = self._target(target_id)
        if target is None:
            return {"target_id": target_id, "status": UNKNOWN,
                    "reasons": ["target mila nahi"]}
        at = _now(now)
        base = {"target_id": target.target_id,
                "project": target.project, "kind": target.kind,
                "name": target.name,
                "last_checked_at": target.last_checked_at,
                "last_response_ms": target.last_response_ms,
                "consecutive_down": target.consecutive_down,
                "open_alerts": [a.alert_id for a in self._alerts
                                if a.target_id == target.target_id
                                and a.status == ALERT_OPEN]}
        if target.last_checked_at is None:
            return {**base, "status": UNKNOWN,
                    "reasons": ["kabhi check nahi hua, isiliye "
                                "UNKNOWN — UP nahi mana jayega"]}
        age = at - target.last_checked_at
        base["age_seconds"] = age
        if age > target.interval_seconds + MISSED_GRACE_SECONDS:
            return {**base, "status": UNKNOWN,
                    "reasons": [
                        f"aakhri check {age / 3600:.1f} ghante purana "
                        f"hai, antaral se zyada — sthiti UNKNOWN, "
                        f"purana {target.last_status} aaj ka sach "
                        f"nahi"]}
        return {**base, "status": target.last_status,
                "reasons": [f"aakhri check par {target.last_status}"]}

    def summary(self, project: Optional[str] = None,
                now: Optional[float] = None) -> dict:
        at = _now(now)
        rows = self.targets(project)
        ginati = {UP: 0, DOWN: 0, UNKNOWN: 0}
        for t in rows:
            ginati[self.current_status(t.target_id, now=at)["status"]] += 1
        return {"project": _project(project) if project else "ALL",
                "total": len(rows), "up": ginati[UP],
                "down": ginati[DOWN], "unknown": ginati[UNKNOWN],
                "open_alerts": len(self.alerts(project, open_only=True))}

    # ------------------------------------------------------------ schedule
    def next_check_due(self, target_id: str) -> Optional[float]:
        target = self._target(target_id)
        if target is None:
            return None
        if target.last_checked_at is None:
            return target.created_at    # kabhi check nahi, turant due
        return target.last_checked_at + target.interval_seconds

    def check_schedule(self, now: Optional[float] = None) -> list:
        """Chhoote check pakdo: due + grace paar ho to alert kholo.

        Ek hi due cycle par duplicate alert nahi banta; check darj
        hote hi missed alert band ho jata hai (record_check mein).
        """
        at = _now(now)
        khule = []
        for target in self._targets.values():
            if not target.active:
                continue
            due = self.next_check_due(target.target_id)
            if at > due + MISSED_GRACE_SECONDS:
                pehle = [a for a in self._alerts
                         if a.target_id == target.target_id
                         and a.kind == ALERT_MISSED
                         and a.status == ALERT_OPEN]
                alert = self._open_alert(
                    target, ALERT_MISSED, at,
                    f"check chhoota: due samay se "
                    f"{(at - due) / 3600:.1f} ghante upar")
                if not pehle:
                    khule.append(alert)
        return khule

    # -------------------------------------------------------------- backup
    def register_backup(self, project: str, what: str, sha256: str, *,
                        size_bytes: int = 0, location_label: str = "",
                        actor_role: str = "", actor: str = "",
                        now: Optional[float] = None) -> tuple:
        blocked = _role_block(actor_role, "backup register")
        if blocked:
            return blocked, None
        proj = _project(project)
        if proj not in PRODUCTS:
            return Decision(BLOCK, [
                f"project {project!r} pehchana nahi; "
                f"sirf {PRODUCTS}"]), None
        kya = (what or "").strip()
        if not kya:
            return Decision(BLOCK, [
                "kya backup hua, woh khali hai"]), None
        bad = secret_reason(kya) or secret_reason(location_label)
        if bad:
            return Decision(BLOCK, [f"backup label BLOCK: {bad}"]), None
        digest = (sha256 or "").strip().lower()
        if not _SHA256_RE.match(digest):
            return Decision(BLOCK, [
                "backup hash BLOCK: sahi SHA-256 (64 hex) lazmi "
                "hai, bina hash backup ka saboot nahi"]), None
        try:
            size = int(size_bytes)
        except (TypeError, ValueError):
            return Decision(BLOCK, ["backup size number nahi hai"]), None
        if size <= 0:
            return Decision(BLOCK, [
                "backup size BLOCK: khali backup taiyaar nahi "
                "mana jata"]), None
        for b in self._backups.values():
            if b.project == proj and b.sha256 == digest:
                return Decision(BLOCK, [
                    f"wahi backup dobara BLOCK: {b.backup_id} "
                    f"pehle se darj hai"]), None
        at = _now(now)
        backup = BackupRecord(
            backup_id=self._next_id("backup", "BKP"), project=proj,
            what=kya, created_at=at, sha256=digest, size_bytes=size,
            location_label=(location_label or "").strip())
        self._backups[backup.backup_id] = backup
        self.audit.append(actor or actor_role, "backup_register", proj,
                          {"backup_id": backup.backup_id, "what": kya,
                           "size_bytes": size}, now=at)
        return Decision(ALLOW, [
            f"backup darj {backup.backup_id}: {proj} '{kya}' — "
            f"restore test bina taiyaar NAHI mana jayega"]), backup

    def record_restore_test(self, backup_id: str, result: str, *,
                            tested_by: str = "", note: str = "",
                            actor_role: str = "", actor: str = "",
                            now: Optional[float] = None) -> tuple:
        blocked = _role_block(actor_role, "restore test darj")
        if blocked:
            return blocked, None
        backup = self._backups.get((backup_id or "").strip())
        if backup is None:
            return Decision(BLOCK, [
                f"backup {backup_id!r} mila nahi"]), None
        natija = (result or "").strip().lower()
        if natija not in (RESTORE_PASS, RESTORE_FAIL):
            return Decision(BLOCK, [
                f"restore natija {result!r} pehchana nahi; "
                f"sirf pass/fail"]), None
        jaanchne_wala = (tested_by or "").strip()
        if not jaanchne_wala:
            return Decision(BLOCK, [
                "restore test kisne kiya, woh lazmi hai"]), None
        bad = secret_reason(note)
        if bad:
            return Decision(BLOCK, [f"restore note BLOCK: {bad}"]), None
        at = _now(now)
        if at < backup.created_at:
            return Decision(BLOCK, [
                "restore test backup banne se pehle ka BLOCK"]), None
        backup.restore_tested_at = at
        backup.restore_test_result = natija
        backup.restore_tested_by = jaanchne_wala
        backup.restore_note = (note or "").strip()
        self.audit.append(actor or actor_role, "backup_restore_test",
                          backup.project,
                          {"backup_id": backup.backup_id,
                           "result": natija}, now=at)
        if natija == RESTORE_PASS:
            return Decision(ALLOW, [
                f"restore test PASS {backup.backup_id}: backup ab "
                f"taiyaar mana jayega (umr seema ke andar)"]), backup
        return Decision(ALLOW, [
            f"restore test FAIL {backup.backup_id}: backup taiyaar "
            f"NAHI hai, naya backup + test lazmi"]), backup

    def backups(self, project: Optional[str] = None) -> list:
        rows = list(self._backups.values())
        if project is not None:
            rows = [b for b in rows if b.project == _project(project)]
        return rows

    def backup_state(self, backup: BackupRecord,
                     now: Optional[float] = None,
                     max_age_days: float = DEFAULT_BACKUP_MAX_AGE_DAYS
                     ) -> dict:
        at = _now(now)
        age_days = (at - backup.created_at) / 86400
        base = {"backup_id": backup.backup_id,
                "project": backup.project, "what": backup.what,
                "age_days": round(age_days, 2),
                "restore_test_result": backup.restore_test_result}
        if backup.restore_test_result is None:
            return {**base, "ready": False, "state": "unverified",
                    "reasons": ["restore test hua hi nahi — backup "
                                "taiyaar nahi mana jayega"]}
        if backup.restore_test_result != RESTORE_PASS:
            return {**base, "ready": False, "state": "restore_failed",
                    "reasons": ["restore test FAIL hai — backup "
                                "taiyaar nahi"]}
        if age_days > max_age_days:
            return {**base, "ready": False, "state": "stale",
                    "reasons": [
                        f"backup {age_days:.1f} din purana hai, seema "
                        f"{max_age_days:g} din — naya backup lazmi"]}
        return {**base, "ready": True, "state": "ready",
                "reasons": ["restore test PASS aur umr seema ke andar"]}

    def backup_readiness(self, project: str,
                         now: Optional[float] = None,
                         max_age_days: float = DEFAULT_BACKUP_MAX_AGE_DAYS
                         ) -> dict:
        """Har 'what' ka aakhri backup taiyaar ho tabhi project taiyaar."""
        proj = _project(project)
        at = _now(now)
        rows = self.backups(proj)
        if not rows:
            return {"project": proj, "ready": False, "items": [],
                    "reasons": ["koi backup darj hi nahi hai"]}
        aakhri: dict = {}
        for b in rows:
            purana = aakhri.get(b.what)
            if purana is None or b.created_at >= purana.created_at:
                aakhri[b.what] = b
        items = [self.backup_state(b, now=at, max_age_days=max_age_days)
                 for b in aakhri.values()]
        ready = all(i["ready"] for i in items)
        wajah = []
        for i in items:
            if not i["ready"]:
                wajah.append(f"{i['what']}: {i['reasons'][0]}")
        if ready:
            wajah = ["sab backup restore-test-pass aur taaza hain"]
        return {"project": proj, "ready": ready, "items": items,
                "reasons": wajah}

    # ---------------------------------------------------- recovery plan
    def set_recovery_plan(self, project: str, priority_services: list, *,
                          rto_minutes: float = 0, rpo_minutes: float = 0,
                          actor_role: str = "", actor: str = "",
                          now: Optional[float] = None) -> tuple:
        blocked = _role_block(actor_role, "recovery plan")
        if blocked:
            return blocked, None
        proj = _project(project)
        if proj not in PRODUCTS:
            return Decision(BLOCK, [
                f"project {project!r} pehchana nahi; "
                f"sirf {PRODUCTS}"]), None
        services = [(s or "").strip() for s in (priority_services or [])]
        services = [s for s in services if s]
        if not services:
            return Decision(BLOCK, [
                "recovery kram khali hai: kaunsi seva pehle "
                "uthegi, woh lazmi hai"]), None
        if len({s.lower() for s in services}) != len(services):
            return Decision(BLOCK, [
                "recovery kram mein duplicate seva BLOCK"]), None
        bad = secret_reason(" ".join(services))
        if bad:
            return Decision(BLOCK, [f"recovery kram BLOCK: {bad}"]), None
        try:
            rto = float(rto_minutes) * 60
            rpo = float(rpo_minutes) * 60
        except (TypeError, ValueError):
            return Decision(BLOCK, ["RTO/RPO number nahi hai"]), None
        if rto <= 0 or rpo <= 0:
            return Decision(BLOCK, [
                "RTO/RPO BLOCK: dono number zero se bade lazmi "
                "hain"]), None
        at = _now(now)
        purana = self._plans.get(proj)
        plan = RecoveryPlan(
            project=proj, priority_services=services,
            rto_seconds=rto, rpo_seconds=rpo, updated_at=at,
            updated_by=(actor or actor_role),
            # Plan badalne se purana restore saboot nahi mitta.
            last_successful_restore_at=(
                purana.last_successful_restore_at if purana else None),
            last_drill_at=purana.last_drill_at if purana else None,
            last_drill_result=(
                purana.last_drill_result if purana else None))
        self._plans[proj] = plan
        self.audit.append(actor or actor_role, "recovery_plan_set", proj,
                          {"priority_services": services,
                           "rto_seconds": rto, "rpo_seconds": rpo},
                          now=at)
        return Decision(ALLOW, [
            f"recovery plan darj {proj}: kram {services}, "
            f"RTO {rto / 60:g} minute, RPO {rpo / 60:g} minute"]), plan

    def record_restore_drill(self, project: str, result: str, *,
                             actor_role: str = "", actor: str = "",
                             now: Optional[float] = None) -> tuple:
        blocked = _role_block(actor_role, "restore drill darj")
        if blocked:
            return blocked, None
        proj = _project(project)
        plan = self._plans.get(proj)
        if plan is None:
            return Decision(BLOCK, [
                f"{proj} recovery plan hai hi nahi, drill darj "
                f"BLOCK"]), None
        natija = (result or "").strip().lower()
        if natija not in (RESTORE_PASS, RESTORE_FAIL):
            return Decision(BLOCK, [
                f"drill natija {result!r} pehchana nahi; "
                f"sirf pass/fail"]), None
        at = _now(now)
        plan.last_drill_at = at
        plan.last_drill_result = natija
        if natija == RESTORE_PASS:
            plan.last_successful_restore_at = at
        self.audit.append(actor or actor_role, "recovery_drill", proj,
                          {"result": natija}, now=at)
        if natija == RESTORE_PASS:
            return Decision(ALLOW, [
                f"drill PASS {proj}: aakhri safal restore darj"]), plan
        return Decision(ALLOW, [
            f"drill FAIL {proj}: aakhri safal restore purana hi "
            f"raha, recovery taiyaar nahi mani jayegi"]), plan

    def recovery_plan(self, project: str) -> Optional[RecoveryPlan]:
        return self._plans.get(_project(project))

    def recovery_status(self, project: str,
                        now: Optional[float] = None) -> dict:
        """Sachchai: plan + taiyaar backup + haal ki safal drill,
        teeno hon tabhi recovery taiyaar."""
        proj = _project(project)
        at = _now(now)
        plan = self._plans.get(proj)
        backup = self.backup_readiness(proj, now=at)
        wajah = []
        if plan is None:
            wajah.append("recovery plan darj hi nahi hai")
        if not backup["ready"]:
            wajah.extend(f"backup: {r}" for r in backup["reasons"])
        drill_taaza = False
        if plan is not None:
            if plan.last_successful_restore_at is None:
                wajah.append("safal restore drill kabhi hui hi nahi")
            else:
                umr_din = (at - plan.last_successful_restore_at) / 86400
                if umr_din > DRILL_MAX_AGE_DAYS:
                    wajah.append(
                        f"aakhri safal restore {umr_din:.0f} din "
                        f"purana hai, seema {DRILL_MAX_AGE_DAYS} din")
                else:
                    drill_taaza = True
        ready = plan is not None and backup["ready"] and drill_taaza
        return {
            "project": proj, "ready": ready,
            "priority_services": (list(plan.priority_services)
                                  if plan else []),
            "rto_seconds": plan.rto_seconds if plan else None,
            "rpo_seconds": plan.rpo_seconds if plan else None,
            "last_successful_restore_at": (
                plan.last_successful_restore_at if plan else None),
            "backup_ready": backup["ready"],
            "reasons": wajah or ["plan, backup aur drill teeno "
                                  "taiyaar hain"],
        }

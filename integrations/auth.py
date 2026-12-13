"""Kabir One Bot — Secure Login + Role-Based Access (ChatGPT Step 101).

Design niyam:
- Password kabhi plaintext save/log nahi hota. PBKDF2-HMAC-SHA256,
  per-user random salt, 200k iterations.
- Session token random 32-byte, sirf uska SHA-256 hash store hota hai,
  expiry ke baad band. Logout par turant radd; password reset aur
  role badalne par us user ke purane saare session radd.
- Roles: OWNER, ADMIN, SUPPORT, DEVELOPER, AUDITOR, CUSTOMER.
  Permission table neeche saaf code mein hai (ROLE_PERMISSIONS).
  Support/Developer ko refund, subscription-edit, permission-change
  aur broker LIVE access NAHI hai. Auditor sirf read-only hai.
  LIVE settings sirf OWNER, aur woh bhi broker written approval +
  legal approval + owner approval record ke saath — warna DISABLED.
  Public register se sirf CUSTOMER banta hai; staff role sirf OWNER
  (permission.change) de sakta hai.
- Country gate auth/consent service layer ke andar bhi hai, sirf
  backend raaste par nahi: CUSTOMER ke liye BOT+India
  registration/login-onboarding/consent BLOCK, unknown country
  BLOCK, client_claim BLOCK (country sirf server/KYC record se).
  KGF/HUB India pehle jaisa ALLOW hai. Staff (OWNER/ADMIN/SUPPORT/
  DEVELOPER/AUDITOR) operator hain, customer nahi — unke login par
  customer country gate nahi lagta, lekin LIVE settings phir bhi
  approval record bina DISABLED rahti hain.
- Consent revoke safety ke liye hamesha khula hai.
- Ye in-memory khaaka hai: asal server par yahi logic database
  (users/sessions table) + HTTPS + rate-limit + 2FA ke peeche lagega.
  Database/server deployment abhi hua NAHI hai.
- Broker API key/token is module mein kabhi nahi aata; woh alag
  encrypted vault ka kaam hai, withdrawal OFF anivarya.
- No network call, no secret, no payment. Standard library only.
"""
from __future__ import annotations

import hashlib
import hmac
import secrets
import time
from dataclasses import dataclass
from typing import Optional

try:  # package ke andar se bhi, seedha file se bhi chal sake
    from .core import ALLOW, BLOCK, DISABLED, Decision
    from .country_access import (BOT, ONBOARDING, REGISTRATION,
                                 SOURCE_SERVER_RECORD, TRADING_LIVE,
                                 ApprovalRecord, CountryAccessGate)
except ImportError:  # pragma: no cover
    from core import ALLOW, BLOCK, DISABLED, Decision
    from country_access import (BOT, ONBOARDING, REGISTRATION,
                                SOURCE_SERVER_RECORD, TRADING_LIVE,
                                ApprovalRecord, CountryAccessGate)

ITERATIONS = 200_000
SESSION_TTL_SECONDS = 12 * 3600

# --- Roles ---------------------------------------------------------------
OWNER = "OWNER"
ADMIN = "ADMIN"
SUPPORT = "SUPPORT"
DEVELOPER = "DEVELOPER"
AUDITOR = "AUDITOR"
CUSTOMER = "CUSTOMER"
ROLES = (OWNER, ADMIN, SUPPORT, DEVELOPER, AUDITOR, CUSTOMER)
STAFF_ROLES = (OWNER, ADMIN, SUPPORT, DEVELOPER, AUDITOR)

# --- Permissions ----------------------------------------------------------
P_CUSTOMER_VIEW = "customer.view"            # customer record dekhna
P_CUSTOMER_SUPPORT = "customer.support"      # shikayat/support jawab
P_DASHBOARD_VIEW_OWN = "dashboard.view_own"  # apna dashboard
P_CONSENT_MANAGE_OWN = "consent.manage_own"  # apna consent grant/revoke
P_SUBSCRIPTION_VIEW = "subscription.view"
P_SUBSCRIPTION_VIEW_OWN = "subscription.view_own"
P_SUBSCRIPTION_EDIT = "subscription.edit"
P_REFUND_PROCESS = "refund.process"
P_PERMISSION_CHANGE = "permission.change"    # role dena/badlana
P_PASSWORD_RESET = "password.reset"          # dusre ka password reset
P_DEPLOYMENT_EXECUTE = "deployment.execute"  # sirf approval record ke saath
P_CODE_STAGING = "code.staging"
P_REPORTS_VIEW = "reports.view"
P_AUDIT_VIEW = "audit.view"
P_BROKER_LIVE_ACCESS = "broker.live.access"
P_BROKER_LIVE_SETTINGS = "broker.live.settings"

ALL_PERMISSIONS = frozenset({
    P_CUSTOMER_VIEW, P_CUSTOMER_SUPPORT, P_DASHBOARD_VIEW_OWN,
    P_CONSENT_MANAGE_OWN, P_SUBSCRIPTION_VIEW, P_SUBSCRIPTION_VIEW_OWN,
    P_SUBSCRIPTION_EDIT, P_REFUND_PROCESS, P_PERMISSION_CHANGE,
    P_PASSWORD_RESET, P_DEPLOYMENT_EXECUTE, P_CODE_STAGING,
    P_REPORTS_VIEW, P_AUDIT_VIEW, P_BROKER_LIVE_ACCESS,
    P_BROKER_LIVE_SETTINGS,
})

# Permission table — yahi ek jagah sach hai. Jo yahan nahi, woh band.
ROLE_PERMISSIONS = {
    # OWNER: poora adhikaar, lekin LIVE settings phir bhi approval
    # record maangti hain (authorize_live_settings dekho).
    OWNER: ALL_PERMISSIONS,
    # ADMIN: manzoor-shuda roz ke kaam. Permission-change aur broker
    # LIVE iske paas NAHI hai.
    ADMIN: frozenset({
        P_CUSTOMER_VIEW, P_CUSTOMER_SUPPORT, P_SUBSCRIPTION_VIEW,
        P_SUBSCRIPTION_EDIT, P_REFUND_PROCESS, P_PASSWORD_RESET,
        P_REPORTS_VIEW, P_AUDIT_VIEW,
    }),
    # SUPPORT: sirf customer madad. Refund, subscription-edit,
    # permission-change, deployment, broker LIVE — sab band.
    SUPPORT: frozenset({
        P_CUSTOMER_VIEW, P_CUSTOMER_SUPPORT, P_SUBSCRIPTION_VIEW,
    }),
    # DEVELOPER: code/staging. Customer, refund, subscription-edit,
    # permission-change, broker LIVE — sab band. Deployment sirf
    # approval record ke saath (authorize_deployment dekho).
    DEVELOPER: frozenset({
        P_CODE_STAGING, P_DEPLOYMENT_EXECUTE,
    }),
    # AUDITOR: read-only. Koi badlaav wala permission nahi.
    AUDITOR: frozenset({
        P_CUSTOMER_VIEW, P_SUBSCRIPTION_VIEW, P_REPORTS_VIEW,
        P_AUDIT_VIEW,
    }),
    # CUSTOMER: sirf apna dashboard/consent/subscription.
    CUSTOMER: frozenset({
        P_DASHBOARD_VIEW_OWN, P_CONSENT_MANAGE_OWN,
        P_SUBSCRIPTION_VIEW_OWN,
    }),
}


def permissions_for(role: str) -> frozenset:
    return ROLE_PERMISSIONS.get((role or "").strip().upper(), frozenset())


def _hash_password(password: str, salt: bytes) -> bytes:
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, ITERATIONS)


@dataclass
class User:
    customer_id: str
    email: str
    salt: bytes
    password_hash: bytes
    created_at: float
    country: str = "IN"
    role: str = CUSTOMER
    product: str = BOT
    country_source: str = "client_claim"


@dataclass
class Session:
    customer_id: str
    token_hash: str
    expires_at: float
    role: str = CUSTOMER


@dataclass
class ConsentRecord:
    customer_id: str
    terms_version: str
    granted_at: float
    revoked: bool = False


class AuthService:
    def __init__(self,
                 country_gate: Optional[CountryAccessGate] = None) -> None:
        self._users: dict[str, User] = {}       # email -> User
        self._sessions: dict[str, Session] = {}  # token_hash -> Session
        self._consents: dict[str, ConsentRecord] = {}
        # Default gate asal haalat hai: permitted list khali, approval 0.
        self.country_gate = country_gate or CountryAccessGate()

    # -- andar ke madadgaar -------------------------------------------------

    def _user_by_id(self, customer_id: str) -> Optional[User]:
        for user in self._users.values():
            if user.customer_id == customer_id:
                return user
        return None

    def has_user(self, customer_id: str) -> bool:
        return self._user_by_id(customer_id) is not None

    def role_of(self, customer_id: str) -> Optional[str]:
        user = self._user_by_id(customer_id)
        return user.role if user else None

    def _customer_gate(self, action: str, product: str, country: str,
                       country_source: str, ip_country=None,
                       residence_country=None, billing_country=None):
        return self.country_gate.check(
            product, action, country, source=country_source,
            ip_country=ip_country, residence_country=residence_country,
            billing_country=billing_country)

    @staticmethod
    def _valid_email(email: str) -> bool:
        return "@" in email and "." in email.split("@")[-1]

    def _create_user(self, email: str, password: str, country: str,
                     role: str, product: str, country_source: str,
                     now: float) -> tuple[bool, str]:
        if not self._valid_email(email):
            return False, "email sahi nahi"
        if len(password or "") < 8:
            return False, "password kam se kam 8 akshar"
        if email in self._users:
            return False, "email pehle se registered hai"
        salt = secrets.token_bytes(16)
        cid = "CUST-" + secrets.token_hex(4).upper()
        self._users[email] = User(cid, email, salt,
                                  _hash_password(password, salt), now,
                                  country, role, product, country_source)
        return True, cid

    # -- registration / staff ------------------------------------------------

    def register(self, email: str, password: str, country: str = "IN",
                 now: Optional[float] = None, *, product: str = BOT,
                 country_source: str = "client_claim",
                 ip_country: Optional[str] = None,
                 residence_country: Optional[str] = None,
                 billing_country: Optional[str] = None) -> tuple[bool, str]:
        """Public registration — sirf CUSTOMER banta hai.

        Country gate service ke andar hai: BOT+India BLOCK, unknown
        BLOCK, client_claim BLOCK. Kuch na diya to default BOT/IN/
        client_claim hai aur BLOCK hoga (DENY_UNTIL_APPROVED) —
        caller ko server/KYC record wala product/country/source
        dena hoga. KGF/HUB India server record se ALLOW hai.
        """
        email = (email or "").strip().lower()
        now = time.time() if now is None else now
        if not self._valid_email(email):
            return False, "email sahi nahi"
        if len(password or "") < 8:
            return False, "password kam se kam 8 akshar"
        decision = self._customer_gate(
            REGISTRATION, product, country, country_source,
            ip_country, residence_country, billing_country)
        if not decision.allowed:
            return False, "; ".join(decision.reasons)
        return self._create_user(email, password, decision.country,
                                 CUSTOMER, decision.product,
                                 country_source, now)

    def create_staff_user(self, actor_role: str, email: str,
                          password: str, role: str,
                          now: Optional[float] = None,
                          *, product: str = BOT,
                          country: str = "IN") -> tuple[bool, str]:
        """Staff account sirf permission.change wala (OWNER) bana sakta
        hai. Staff operator hai, customer nahi — isiliye customer
        country gate yahan nahi lagta; LIVE phir bhi band rahega."""
        email = (email or "").strip().lower()
        role = (role or "").strip().upper()
        now = time.time() if now is None else now
        gate = self.authorize(actor_role, P_PERMISSION_CHANGE)
        if not gate.allowed:
            return False, "; ".join(gate.reasons)
        if role not in STAFF_ROLES:
            return False, "staff role sahi nahi: %r" % role
        return self._create_user(email, password, country, role,
                                 (product or BOT).strip().upper(),
                                 SOURCE_SERVER_RECORD, now)

    def change_role(self, actor_role: str, email: str,
                    new_role: str) -> tuple[bool, str]:
        """Role badalna sirf OWNER (permission.change). Badalte hi us
        user ke purane session radd — purana adhikaar nahi chalega."""
        email = (email or "").strip().lower()
        new_role = (new_role or "").strip().upper()
        gate = self.authorize(actor_role, P_PERMISSION_CHANGE)
        if not gate.allowed:
            return False, "; ".join(gate.reasons)
        if new_role not in ROLES:
            return False, "role sahi nahi: %r" % new_role
        user = self._users.get(email)
        if user is None:
            return False, "user nahi mila"
        user.role = new_role
        self.revoke_all_sessions(user.customer_id)
        return True, new_role

    # -- login / session ------------------------------------------------------

    def login(self, email: str, password: str,
              now: Optional[float] = None) -> tuple[bool, dict]:
        email = (email or "").strip().lower()
        now = time.time() if now is None else now
        user = self._users.get(email)
        # User na mile tab bhi utna hi samay lo (timing hamla roko)
        salt = user.salt if user else b"\x00" * 16
        candidate = _hash_password(password or "", salt)
        if user is None or not hmac.compare_digest(candidate, user.password_hash):
            return False, {"reason": "email ya password galat"}
        # CUSTOMER login-onboarding par country gate: BOT+India,
        # unknown country aur client_claim record BLOCK. Staff
        # operator login par ye gate nahi lagta.
        if user.role == CUSTOMER:
            decision = self._customer_gate(
                ONBOARDING, user.product, user.country,
                user.country_source)
            if not decision.allowed:
                return False, {"reason": "; ".join(decision.reasons),
                               "gate_status": decision.status,
                               "live_status": "DISABLED"}
        token = secrets.token_urlsafe(32)
        token_hash = hashlib.sha256(token.encode()).hexdigest()
        self._sessions[token_hash] = Session(user.customer_id, token_hash,
                                             now + SESSION_TTL_SECONDS,
                                             user.role)
        return True, {"customer_id": user.customer_id, "session_token": token,
                      "role": user.role, "product": user.product,
                      "expires_at": now + SESSION_TTL_SECONDS}

    def authenticate(self, token: str,
                     now: Optional[float] = None) -> Optional[str]:
        sess = self._session(token, now)
        return sess.customer_id if sess else None

    def _session(self, token: str,
                 now: Optional[float] = None) -> Optional[Session]:
        if not token:
            return None
        now = time.time() if now is None else now
        token_hash = hashlib.sha256(token.encode()).hexdigest()
        sess = self._sessions.get(token_hash)
        if sess is None or now >= sess.expires_at:
            self._sessions.pop(token_hash, None)
            return None
        return sess

    def session_info(self, token: str,
                     now: Optional[float] = None) -> Optional[dict]:
        sess = self._session(token, now)
        if sess is None:
            return None
        return {"customer_id": sess.customer_id, "role": sess.role,
                "expires_at": sess.expires_at,
                "permissions": sorted(permissions_for(sess.role))}

    def logout(self, token: str) -> bool:
        if not token:
            return False
        token_hash = hashlib.sha256(token.encode()).hexdigest()
        return self._sessions.pop(token_hash, None) is not None

    def revoke_all_sessions(self, customer_id: str) -> int:
        doomed = [h for h, s in self._sessions.items()
                  if s.customer_id == customer_id]
        for h in doomed:
            self._sessions.pop(h, None)
        return len(doomed)

    def reset_password(self, email: str, new_password: str,
                       *, current_password: Optional[str] = None,
                       actor_role: Optional[str] = None) -> tuple[bool, str]:
        """Password reset: ya to sahi current password, ya
        password.reset permission wala staff (OWNER/ADMIN). Reset
        hote hi purane saare session radd. Naya salt + hash banta
        hai; password kabhi plain store/log nahi hota."""
        email = (email or "").strip().lower()
        user = self._users.get(email)
        if user is None:
            return False, "user nahi mila"
        if len(new_password or "") < 8:
            return False, "password kam se kam 8 akshar"
        if current_password is not None:
            candidate = _hash_password(current_password, user.salt)
            if not hmac.compare_digest(candidate, user.password_hash):
                return False, "current password galat"
        elif not self.authorize(actor_role or "",
                                P_PASSWORD_RESET).allowed:
            return False, ("password reset ke liye current password ya "
                           "OWNER/ADMIN permission lazmi hai")
        user.salt = secrets.token_bytes(16)
        user.password_hash = _hash_password(new_password, user.salt)
        self.revoke_all_sessions(user.customer_id)
        return True, "password reset, purane session radd"

    # -- consent (service layer) ----------------------------------------------

    def grant_consent(self, customer_id: str,
                      terms_version: str = "v1",
                      now: Optional[float] = None) -> Decision:
        """Consent grant par country gate: BOT+India / unknown /
        client_claim customer ka consent BLOCK. Record save hue
        product/country/source se jaanch hoti hai, client ke kehne
        se nahi."""
        now = time.time() if now is None else now
        user = self._user_by_id(customer_id)
        if user is None:
            return Decision(BLOCK, ["customer record nahi mila, "
                                    "consent band"])
        if user.role != CUSTOMER:
            return Decision(BLOCK, ["consent sirf customer ka hota hai"])
        decision = self._customer_gate(ONBOARDING, user.product,
                                       user.country, user.country_source)
        if not decision.allowed:
            return Decision(decision.status, list(decision.reasons))
        self._consents[customer_id] = ConsentRecord(
            customer_id, terms_version, now, revoked=False)
        return Decision(ALLOW, ["consent granted (terms %s)"
                                % terms_version])

    def revoke_consent(self, customer_id: str) -> Decision:
        """Revoke safety ke liye hamesha khula hai, gate nahi lagta."""
        rec = self._consents.get(customer_id)
        if rec is not None:
            rec.revoked = True
        return Decision(ALLOW, ["consent revoked"])

    def consent_status(self, customer_id: str) -> dict:
        rec = self._consents.get(customer_id)
        if rec is None:
            return {"customer_id": customer_id, "consent": "none"}
        return {"customer_id": customer_id,
                "consent": "revoked" if rec.revoked else "granted",
                "terms_version": rec.terms_version,
                "granted_at": rec.granted_at}

    # -- RBAC jaanch ------------------------------------------------------------

    def authorize(self, role: str, permission: str) -> Decision:
        """Role ko permission hai ya nahi. Unknown role/permission
        hamesha BLOCK (DENY_UNTIL_APPROVED)."""
        role = (role or "").strip().upper()
        permission = (permission or "").strip()
        if role not in ROLES:
            return Decision(BLOCK, ["unknown role %r: blocked" % role])
        if permission not in ALL_PERMISSIONS:
            return Decision(BLOCK, ["unknown permission %r: blocked"
                                    % permission])
        if permission in ROLE_PERMISSIONS[role]:
            return Decision(ALLOW, ["%s ko %s allowed hai"
                                    % (role, permission)])
        return Decision(BLOCK, ["%s ko %s allowed NAHI hai"
                                % (role, permission)])

    def authorize_live_settings(
            self, role: str, *, product: str = BOT, country: str = "",
            approval_record: Optional[ApprovalRecord] = None) -> Decision:
        """LIVE settings sirf OWNER, aur woh bhi broker written
        approval + legal approval + owner approval record ke saath.
        Record na ho ya adhoora ho to OWNER ke liye bhi DISABLED —
        koi chhupa raasta nahi."""
        role = (role or "").strip().upper()
        if role != OWNER:
            return Decision(BLOCK, [
                "LIVE settings sirf OWNER ke liye hain; %s ko broker "
                "LIVE access NAHI hai" % (role or "unknown")])
        product = (product or BOT).strip().upper()
        country = (country or "").strip().upper()
        if approval_record is None or not approval_record.live_approved:
            return Decision(DISABLED, [
                "LIVE settings DISABLED: broker written approval, "
                "legal approval aur owner approval teeno record "
                "lazmi hain"])
        if (approval_record.product.strip().upper() != product
                or approval_record.country.strip().upper() != country):
            return Decision(DISABLED, [
                "LIVE settings DISABLED: approval record is "
                "product/country ke liye nahi hai"])
        gate = CountryAccessGate(
            permitted_bot_countries={country} if country else set(),
            approvals=[approval_record])
        decision = gate.check(product, TRADING_LIVE, country,
                              source=SOURCE_SERVER_RECORD)
        if decision.allowed:
            return Decision(ALLOW, [
                "LIVE settings OWNER ke liye khuli hain: teeno "
                "approval record par hain (asal LIVE phir bhi "
                "controlled test ke baad hi)"])
        return Decision(DISABLED, list(decision.reasons))

    def authorize_deployment(self, role: str,
                             approval_ref: str = "") -> Decision:
        """Deployment: OWNER seedha; DEVELOPER sirf approval record
        (ref) ke saath; baaki sab BLOCK."""
        role = (role or "").strip().upper()
        if role == OWNER:
            return Decision(ALLOW, ["OWNER deployment allowed hai"])
        if role == DEVELOPER and (approval_ref or "").strip():
            return Decision(ALLOW, [
                "DEVELOPER deployment approval record ke saath "
                "allowed hai"])
        if role == DEVELOPER:
            return Decision(BLOCK, [
                "DEVELOPER deployment approval record bina band hai"])
        return Decision(BLOCK, ["%s ko deployment allowed NAHI hai"
                                % (role or "unknown")])

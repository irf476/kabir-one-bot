"""
Kabir One Bot — Country-Product Access Gate (DENY_UNTIL_APPROVED)

Blackboard Directive update (12 Dec 2026): kaam ka daayra India +
worldwide hai, lekin project-wise bandish lazmi hai:

  * KGF / HUB : India ALLOW (applicable rules ke saath);
                worldwide country-review poora hone tak WAIT.
  * BOT       : India (IN) hamesha BLOCK — registration, onboarding,
                payment, trading, ads sab — jab tak written permission
                record na ho. Approval record ke bina koi raasta nahi.
                Worldwide sirf verified permitted country list mein
                enquiry ALLOW; LIVE hamesha DISABLED jab tak broker
                written approval + legal approval + owner approval
                teeno record na hon.
  * Unknown / unverified country: BLOCK.
  * Country client ke kehne se nahi aata — sirf server/KYC record se.
    Isiliye `source` har call mein lazmi hai; client_claim = BLOCK.
  * IP country != residence/billing country (VPN/location mismatch):
    manual review ke liye WAIT.

Ye module core.GeoBlock ka duplicate nahi hai: GeoBlock order ke samay
mode (paper/demo/live) jaanchta hai; ye gate usse pehle product x
country x action (enquiry/registration/payment/ads/trading) jaanchta
hai. Dono saath chal sakte hain; sakht wala faisla jeetega.

Default haalat (aaj ki sachchai): permitted country list KHALI hai,
approval record ek bhi nahi — isiliye Bot kahin bhi ALLOW nahi hota
aur LIVE har jagah DISABLED hai. List/record sirf asal saboot ke baad
constructor se diye jayenge; code mein koi chhupa raasta nahi hai.

No network call, no secret, no payment. Standard library only.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional

try:  # package ke andar se bhi, seedha file se bhi chal sake
    from .core import ALLOW, BLOCK, WAIT, DISABLED, RESTRICTED_COUNTRIES
except ImportError:  # pragma: no cover
    from core import ALLOW, BLOCK, WAIT, DISABLED, RESTRICTED_COUNTRIES

# Products — teeno alag, kabhi mix nahi.
KGF = "KGF"
HUB = "HUB"
BOT = "BOT"
PRODUCTS = (KGF, HUB, BOT)

# Actions jo gate jaanchta hai.
ENQUIRY = "enquiry"
REGISTRATION = "registration"
ONBOARDING = "onboarding"
PAYMENT = "payment"
ADS = "ads"
TRADING_PAPER = "trading_paper"
TRADING_LIVE = "trading_live"
ACTIONS = (ENQUIRY, REGISTRATION, ONBOARDING, PAYMENT, ADS,
           TRADING_PAPER, TRADING_LIVE)

# Country kahan se aaya — sirf ye do source maanya hain.
SOURCE_SERVER_RECORD = "server_record"
SOURCE_KYC_RECORD = "kyc_record"
TRUSTED_SOURCES = (SOURCE_SERVER_RECORD, SOURCE_KYC_RECORD)

# ISO-3166 alpha-2 codes (officially assigned). Is suchi ke bahar ka
# code unknown maana jayega aur BLOCK hoga.
_ISO_ALPHA2 = frozenset(
    "AD AE AF AG AI AL AM AO AQ AR AS AT AU AW AX AZ BA BB BD BE BF BG "
    "BH BI BJ BL BM BN BO BQ BR BS BT BV BW BY BZ CA CC CD CF CG CH CI "
    "CK CL CM CN CO CR CU CV CW CX CY CZ DE DJ DK DM DO DZ EC EE EG EH "
    "ER ES ET FI FJ FK FM FO FR GA GB GD GE GF GG GH GI GL GM GN GP GQ "
    "GR GS GT GU GW GY HK HM HN HR HT HU ID IE IL IM IN IO IQ IR IS IT "
    "JE JM JO JP KE KG KH KI KM KN KP KR KW KY KZ LA LB LC LI LK LR LS "
    "LT LU LV LY MA MC MD ME MF MG MH MK ML MM MN MO MP MQ MR MS MT MU "
    "MV MW MX MY MZ NA NC NE NF NG NI NL NO NP NR NU NZ OM PA PE PF PG "
    "PH PK PL PM PN PR PS PT PW PY QA RE RO RS RU RW SA SB SC SD SE SG "
    "SH SI SJ SK SL SM SN SO SR SS ST SV SX SY SZ TC TD TF TG TH TJ TK "
    "TL TM TN TO TR TT TV TW TZ UA UG UM US UY UZ VA VC VE VG VI VN VU "
    "WF WS YE YT ZA ZM ZW".split())


@dataclass
class ApprovalRecord:
    """Written approvals ka record. Khali ref = approval nahi hai.

    LIVE ke liye teeno lazmi hain: broker ki likhit manzoori, legal
    approval, aur owner (Kabir) ki likhit manzoori. Bot-India ka
    non-live raasta bhi legal + owner written permission record ke
    bina nahi khulta.
    """
    product: str
    country: str
    broker_written_approval_ref: str = ""
    legal_approval_ref: str = ""
    owner_approval_ref: str = ""

    @property
    def live_approved(self) -> bool:
        return bool(self.broker_written_approval_ref.strip()
                    and self.legal_approval_ref.strip()
                    and self.owner_approval_ref.strip())

    @property
    def written_permission(self) -> bool:
        return bool(self.legal_approval_ref.strip()
                    and self.owner_approval_ref.strip())


@dataclass
class AccessDecision:
    status: str  # ALLOW / BLOCK / WAIT / DISABLED (core jaisa hi)
    reasons: list = field(default_factory=list)
    product: str = ""
    country: str = ""
    action: str = ""
    source: str = ""

    @property
    def allowed(self) -> bool:
        return self.status == ALLOW

    @property
    def live_enabled(self) -> bool:
        return self.action == TRADING_LIVE and self.status == ALLOW


def _norm(code: Optional[str]) -> str:
    return (code or "").strip().upper()


class CountryAccessGate:
    """DENY_UNTIL_APPROVED country-product gate.

    permitted_bot_countries: verified permitted desh (Bot enquiry ke
        liye). Default khali — aaj koi desh verified permitted nahi.
    reviewed_worldwide_countries: KGF/HUB ke liye jinka country-review
        poora ho chuka hai. Baaki worldwide WAIT rahega.
    approvals: ApprovalRecord ki suchi (product + country ke hisaab se).
    """

    def __init__(self,
                 permitted_bot_countries: Optional[set] = None,
                 reviewed_worldwide_countries: Optional[set] = None,
                 approvals: Optional[list] = None) -> None:
        self.permitted_bot_countries = {
            _norm(c) for c in (permitted_bot_countries or set())}
        self.reviewed_worldwide_countries = {
            _norm(c) for c in (reviewed_worldwide_countries or set())}
        self.approvals = list(approvals or [])

    # -- andar ke madadgaar -------------------------------------------------

    def _approval(self, product: str, country: str) -> Optional[ApprovalRecord]:
        for rec in self.approvals:
            if rec.product == product and _norm(rec.country) == country:
                return rec
        return None

    def _decide(self, status, reasons, product, country, action, source=""):
        return AccessDecision(status=status, reasons=list(reasons),
                              product=product, country=country,
                              action=action, source=source)

    # -- mukhya jaanch -------------------------------------------------------

    def check(self, product: str, action: str, country: str, *,
              source: str,
              ip_country: Optional[str] = None,
              residence_country: Optional[str] = None,
              billing_country: Optional[str] = None) -> AccessDecision:
        """Ek product/action/country ke liye faisla do.

        `source` lazmi hai aur sirf server_record / kyc_record chalega;
        client ke khud bataye desh par kabhi ALLOW nahi milega.
        """
        product = (product or "").strip().upper()
        action = (action or "").strip().lower()
        cc = _norm(country)

        def out(status, reasons):
            return self._decide(status, reasons, product, cc, action, source)

        # 1. Pehchan ki jaanch — galat product/action/country = BLOCK.
        if product not in PRODUCTS:
            return out(BLOCK, ["unknown product %r: blocked" % product])
        if action not in ACTIONS:
            return out(BLOCK, ["unknown action %r: blocked" % action])
        if source not in TRUSTED_SOURCES:
            return out(BLOCK, [
                "country source %r not trusted: country must come from "
                "server/KYC record, never from client claim" % source])
        if not cc or cc not in _ISO_ALPHA2:
            return out(BLOCK, [
                "customer country unknown/unverified (%r): blocked "
                "until verified from server/KYC record" % cc])
        if cc in RESTRICTED_COUNTRIES:
            return out(DISABLED, [
                "country %s is on the restricted list" % cc])

        # 2. Bot + India: sakht bandish, approval record ke bina koi
        #    raasta nahi (enquiry samet har action).
        if product == BOT and cc == "IN":
            rec = self._approval(BOT, "IN")
            if rec is None or not rec.written_permission:
                return out(BLOCK, [
                    "Kabir One Bot India mein band hai: registration, "
                    "onboarding, payment, trading aur ads sab blocked "
                    "jab tak written permission record na ho"])
            if action == TRADING_LIVE and not rec.live_approved:
                return out(DISABLED, [
                    "Bot LIVE India DISABLED: broker written approval, "
                    "legal approval aur owner approval teeno record "
                    "lazmi hain"])
            # Written permission record hai — aage mismatch jaanch hogi.

        # 3. Location mismatch (VPN shaq): manual review WAIT.
        seen = {}
        for label, code in (("ip", ip_country),
                            ("residence", residence_country),
                            ("billing", billing_country)):
            code = _norm(code)
            if code:
                if code not in _ISO_ALPHA2:
                    return out(BLOCK, [
                        "%s country unknown/unverified (%r): blocked"
                        % (label, code)])
                seen[label] = code
        if len(set(seen.values())) > 1 or (
                seen and cc not in seen.values()):
            detail = ", ".join("%s=%s" % kv for kv in sorted(seen.items()))
            return out(WAIT, [
                "location mismatch (%s, record country=%s): manual "
                "review lazmi hai, tab tak WAIT" % (detail, cc)])

        # 4. Product ke hisaab se faisla.
        if product in (KGF, HUB):
            if cc == "IN":
                return out(ALLOW, [
                    "%s India ALLOW (applicable rules, terms aur "
                    "disclaimer ke saath)" % product])
            if cc in self.reviewed_worldwide_countries:
                return out(ALLOW, [
                    "%s %s ALLOW: country-review poora hai"
                    % (product, cc)])
            return out(WAIT, [
                "%s %s: country-review pending hai, review poora "
                "hone tak WAIT" % (product, cc)])

        # BOT, India ke bahar (ya India written-permission ke saath).
        rec = self._approval(BOT, cc)
        if action == TRADING_LIVE:
            if rec is not None and rec.live_approved and (
                    cc in self.permitted_bot_countries or cc == "IN"):
                return out(ALLOW, [
                    "Bot LIVE %s ALLOW: broker written approval, legal "
                    "approval aur owner approval teeno record par hain"
                    % cc])
            return out(DISABLED, [
                "Bot LIVE %s DISABLED: broker written approval, legal "
                "approval aur owner approval teeno record lazmi hain; "
                "bina teeno ke LIVE kabhi ALLOW nahi" % cc])
        if cc == "IN":  # yahan sirf written permission record ke saath
            return out(ALLOW, [
                "Bot India %s ALLOW: written permission record maujood "
                "hai (LIVE phir bhi alag se teeno approval maangega)"
                % action])
        if cc in self.permitted_bot_countries:
            return out(ALLOW, [
                "Bot %s %s ALLOW: verified permitted country hai "
                "(LIVE isse nahi khulta)" % (cc, action)])
        return out(BLOCK, [
            "Bot %s: verified permitted country list mein nahi hai; "
            "DENY_UNTIL_APPROVED — approval saboot ke bina BLOCK" % cc])

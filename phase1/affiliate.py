"""Kabir One Bot — Affiliate 40% tracking prototype (local, 13 Dec 2026).

Niyam: commission 40% sirf confirmed+settled payment par; click/
enquiry/registration par 0; refund par adjustment; India excluded;
guaranteed income ka koi daava nahi. Local prototype — production
backend deploy owner haan + country verification ke baad hi.
"""
from __future__ import annotations
import hashlib
from dataclasses import dataclass, field
from decimal import Decimal, ROUND_HALF_UP

RATE = Decimal("0.40")
BLOCKED_COUNTRIES = {"IN", "INDIA"}

def _money(x): return Decimal(str(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

@dataclass
class Partner:
    partner_id: str
    country: str
    referral_code: str
    balance: Decimal = Decimal("0.00")
    entries: list = field(default_factory=list)

class AffiliateTracker:
    def __init__(self):
        self.partners = {}       # referral_code -> Partner
        self.payments = {}       # payment_id -> dict

    def register(self, partner_id: str, country: str) -> Partner:
        if country.strip().upper() in BLOCKED_COUNTRIES:
            raise ValueError("India excluded — partner registration blocked")
        code = "KOB-" + hashlib.sha256(partner_id.encode()).hexdigest()[:10].upper()
        if code in self.partners:
            return self.partners[code]  # idempotent, duplicate nahi
        p = Partner(partner_id, country.strip().upper(), code)
        self.partners[code] = p
        return p

    def referral_link(self, code: str) -> str:
        return f"https://kabir-one-bot.pages.dev/?ref={code}"

    def record_click_or_enquiry(self, code: str, kind: str):
        # Click/enquiry par commission hamesha 0 — sirf record
        p = self.partners[code]
        p.entries.append({"kind": kind, "commission": "0.00"})
        return Decimal("0.00")

    def record_payment(self, code: str, payment_id: str, amount,
                       confirmed: bool, settled: bool, country: str):
        if country.strip().upper() in BLOCKED_COUNTRIES:
            raise ValueError("India payment excluded")
        if payment_id in self.payments:
            return self.payments[payment_id]["commission"]  # duplicate safe
        p = self.partners[code]
        commission = _money(Decimal(str(amount)) * RATE) if (confirmed and settled) else Decimal("0.00")
        self.payments[payment_id] = {"code": code, "amount": _money(amount),
                                     "commission": commission, "refunded": False}
        if commission > 0:
            p.balance += commission
            p.entries.append({"kind": "commission", "payment": payment_id,
                              "commission": str(commission)})
        return commission

    def record_refund(self, payment_id: str, refund_amount):
        pay = self.payments.get(payment_id)
        if pay is None:
            raise ValueError("unknown payment")
        if pay["refunded"]:
            return Decimal("0.00")  # duplicate refund safe
        pay["refunded"] = True
        clawback = _money(Decimal(str(refund_amount)) * RATE)
        clawback = min(clawback, pay["commission"])
        p = self.partners[pay["code"]]
        p.balance -= clawback
        p.entries.append({"kind": "refund_adjustment", "payment": payment_id,
                          "commission": str(-clawback)})
        return -clawback

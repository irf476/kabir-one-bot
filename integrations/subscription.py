"""Kabir One Bot — Monthly Subscription + Activation module.

Business model (Kabir final, 12 Dec 2026):
- Kamai Monthly Subscription se. Customer ka paisa/capital uske apne
  broker/exchange account mein; Bot kabhi funds nahi leta.
- Daam: base rate par 40% discount (12 Dec order). India Paper
  Rs235 base -> Rs141/30 din barkarar.
- Payment verify hue bina activation NAHI. Duplicate payment id
  dobara activate nahi karega. Refund par subscription radd.
- Subscription khatm = Auto Trading band (gate). Free Paper Demo
  seemit trial bina subscription chal sakta hai, Live/Demo auto nahi.
- Ye module payment gateway ko call nahi karta; gateway webhook/manual
  verification ka record yahan aata hai. Asli gateway jodna server
  phase ka kaam hai (Razorpay/PayPal naye link pending).

Country gate (12 Dec 2026 Blackboard, teesra module): gate ab service
ke andar bhi hai, sirf backend raaste par nahi — seedhi activate()
call par bhi BOT+India activation/payment BLOCK hai. Country sirf
server/KYC record source se aayega; client_claim BLOCK, unknown
country BLOCK, default gate par koi desh permitted nahi
(DENY_UNTIL_APPROVED). india_paper_30d plan record purane hisaab ke
liye barkarar hai lekin BLOCKED hai aur public list mein nahi aata —
Bot India band hai jab tak permission + broker likhit manzoori na
mile. LIVE auto_gate par hamesha DISABLED hai.
"""
from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Optional

from .core import ALLOW, BLOCK, DISABLED, Decision, OrderLog
from .country_access import BOT, PAYMENT, CountryAccessGate

INDIA_PLAN_BLOCK_REASON = (
    "india_paper_30d BLOCKED: Kabir One Bot India mein band hai — "
    "registration, onboarding, payment, trading aur ads sab blocked "
    "jab tak permission aur broker ki likhit manzoori na mile")

# Base rate -> 40% OFF bikri daam (kabir-one-bot-price-40discount-12dec)
PLANS = {
    # Purana record (Rs141) hisaab ke liye barkarar, lekin plan band:
    # public list mein nahi, activation kisi desh se nahi.
    "india_paper_30d": {"name": "India Paper Trading", "days": 30,
                        "base_inr": 235, "price_inr": 141, "modes": ("paper",),
                        "public": False, "status": "BLOCKED",
                        "block_reason": INDIA_PLAN_BLOCK_REASON},
    "bot_trial_7d": {"name": "Bot Trial 7 Days", "days": 7,
                     "base_usd": 30, "price_usd": 18, "modes": ("paper", "demo")},
    # Phase 1 (12 Dec): 15-din plan. Base 1-mahine ke base ($120) ka
    # aadha = $60, 40% OFF par $36. Modes paper/demo hi; Live Phase 2
    # anumati ke baad hi khulega.
    "bot_15d": {"name": "Bot 15 Days", "days": 15,
                "base_usd": 60, "price_usd": 36, "modes": ("paper", "demo")},
    "bot_1m": {"name": "Bot 1 Month", "days": 30,
               "base_usd": 120, "price_usd": 72, "modes": ("paper", "demo", "live")},
    "bot_3m": {"name": "Bot 3 Months", "days": 90,
               "base_usd": 300, "price_usd": 180, "modes": ("paper", "demo", "live")},
    "bot_6m": {"name": "Bot 6 Months", "days": 180,
               "base_usd": 520, "price_usd": 312, "modes": ("paper", "demo", "live")},
    "bot_12m": {"name": "Bot 12 Months", "days": 365,
                "base_usd": 900, "price_usd": 540, "modes": ("paper", "demo", "live")},
}
DISCOUNT_PCT = 40


def public_plans() -> list:
    """Public /plans suchi: sirf bikri yogya plan, BLOCKED plan bahar."""
    return [{"plan_id": pid, **plan, "modes": list(plan["modes"])}
            for pid, plan in PLANS.items() if plan.get("public", True)]


def blocked_plans() -> list:
    """Band plan, saaf BLOCK label + reason ke saath (daam nahi dikhta
    bikri ke liye; record sirf pehchan aur wajah ke liye hai)."""
    return [{"plan_id": pid, "name": plan["name"], "status": "BLOCKED",
             "block_reason": plan.get("block_reason", "blocked")}
            for pid, plan in PLANS.items() if not plan.get("public", True)]


@dataclass
class Subscription:
    customer_id: str
    plan_id: str
    payment_id: str
    amount: float
    currency: str
    activated_at: float
    expires_at: float
    status: str = "active"          # active | expired | refunded | cancelled
    verified_by: str = "manual"     # manual | webhook
    country: str = ""               # server/KYC record wala desh
    country_source: str = ""        # server_record | kyc_record

    def is_active(self, now: Optional[float] = None) -> bool:
        now = time.time() if now is None else now
        return self.status == "active" and now < self.expires_at


class SubscriptionService:
    """Payment record -> activation -> expiry/refund -> Auto gate."""

    def __init__(self, log: Optional[OrderLog] = None,
                 country_gate: Optional[CountryAccessGate] = None) -> None:
        self._subs: dict[str, Subscription] = {}
        self._seen_payments: set[str] = set()
        self.log = log or OrderLog()
        # Default gate asal haalat hai: permitted list khali, approval 0.
        self.country_gate = country_gate or CountryAccessGate()

    def activate(self, customer_id: str, plan_id: str, payment_id: str,
                 amount: float, currency: str, verified: bool,
                 verified_by: str = "manual",
                 now: Optional[float] = None, *,
                 country: str = "", country_source: str = "client_claim",
                 ip_country: Optional[str] = None,
                 residence_country: Optional[str] = None,
                 billing_country: Optional[str] = None) -> Decision:
        """Activation se pehle country gate lazmi hai.

        Country sirf server/KYC record se: caller ko record wala desh
        aur uska source dena hoga. Kuch na diya to client_claim maana
        jayega aur BLOCK hoga — seedhi call se bhi Bot-India ya
        unknown-desh activation nahi khulega.
        """
        now = time.time() if now is None else now
        plan = PLANS.get(plan_id)
        if plan is None:
            return Decision(BLOCK, [f"unknown plan {plan_id}"])
        if not plan.get("public", True):
            return Decision(BLOCK, [plan.get("block_reason",
                                             "plan BLOCKED hai")])
        gate = self.country_gate.check(
            BOT, PAYMENT, country, source=country_source,
            ip_country=ip_country, residence_country=residence_country,
            billing_country=billing_country)
        if not gate.allowed:
            return Decision(gate.status, list(gate.reasons))
        if not verified:
            return Decision(BLOCK, ["payment verify nahi hua, activation band"])
        if payment_id in self._seen_payments:
            return Decision(BLOCK, ["duplicate payment id, dobara activation nahi"])
        expected = plan.get("price_inr") if currency == "INR" else plan.get("price_usd")
        if expected is None or abs(amount - expected) > 0.01:
            return Decision(BLOCK, [f"amount mel nahi: {amount} {currency}, "
                                   f"plan daam {expected}"])
        self._seen_payments.add(payment_id)
        sub = Subscription(customer_id, plan_id, payment_id, amount, currency,
                           now, now + plan["days"] * 86400, "active", verified_by,
                           country=gate.country, country_source=country_source)
        self._subs[customer_id] = sub
        self.log.record("subscription_activated",
                        {"customer_id": customer_id, "plan": plan_id,
                         "payment_id": payment_id, "expires_at": sub.expires_at,
                         "country": gate.country,
                         "country_source": country_source})
        return Decision(ALLOW, [f"{plan['name']} active, {plan['days']} din"])

    def refund(self, customer_id: str, reason: str = "refund") -> Decision:
        sub = self._subs.get(customer_id)
        if sub is None:
            return Decision(BLOCK, ["subscription nahi mila"])
        sub.status = "refunded"
        self.log.record("subscription_refunded",
                        {"customer_id": customer_id, "reason": reason})
        return Decision(ALLOW, ["subscription radd, Auto band"])

    def expire(self, customer_id: str, reason: str = "expiry") -> Decision:
        """Entitlement expiry par subscription band (Step 104 jod).

        Refund se alag hai: paisa wapas nahi, sirf access band.
        """
        sub = self._subs.get(customer_id)
        if sub is None:
            return Decision(BLOCK, ["subscription nahi mila"])
        if sub.status == "refunded":
            return Decision(ALLOW, ["subscription pehle se refunded hai"])
        sub.status = "expired"
        self.log.record("subscription_expired",
                        {"customer_id": customer_id, "reason": reason})
        return Decision(ALLOW, ["subscription expiry, Auto band"])

    def status(self, customer_id: str, now: Optional[float] = None) -> dict:
        sub = self._subs.get(customer_id)
        if sub is None:
            return {"customer_id": customer_id, "status": "none", "active": False}
        active = sub.is_active(now)
        return {"customer_id": customer_id, "plan": sub.plan_id,
                "status": sub.status if active or sub.status != "active"
                else "expired",
                "active": active, "expires_at": sub.expires_at,
                "country": sub.country,
                "country_source": sub.country_source,
                "live_status": "DISABLED"}

    def auto_gate(self, customer_id: str, mode: str,
                  now: Optional[float] = None) -> Decision:
        """Auto ON se pehle subscription jaanch. Free paper demo seemit.

        LIVE hamesha DISABLED: plan ke modes mein "live" likha hona
        anumati nahi hai — broker likhit manzoori + legal + owner
        approval bina LIVE kabhi nahi khulega.
        """
        if mode == "live":
            return Decision(DISABLED, [
                "LIVE DISABLED: broker likhit manzoori, legal approval "
                "aur owner approval bina live auto band hai"])
        if mode == "paper":
            return Decision(ALLOW, ["paper demo seemit trial"])
        sub = self._subs.get(customer_id)
        if sub is None or not sub.is_active(now):
            return Decision(BLOCK, ["subscription active nahi, Auto band"])
        if mode not in PLANS[sub.plan_id]["modes"]:
            return Decision(BLOCK, [f"plan {sub.plan_id} mein {mode} mode nahi"])
        return Decision(ALLOW, ["subscription active"])

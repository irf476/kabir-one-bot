"""Subscription + Backend test — bina server/key/kharcha."""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from integrations.backend import Backend
from integrations.country_access import CountryAccessGate
from integrations.market_data import MarketSnapshot
from integrations.subscription import PLANS, SubscriptionService

PASS = FAIL = 0


def check(name, cond):
    global PASS, FAIL
    if cond:
        PASS += 1
        print(f"PASS {name}")
    else:
        FAIL += 1
        print(f"FAIL {name}")


# Daam hisaab: base par 40% OFF
for pid, p in PLANS.items():
    base = p.get("base_inr") or p.get("base_usd")
    price = p.get("price_inr") or p.get("price_usd")
    check(f"daam 40% off {pid}", abs(base * 0.6 - price) < 1.0)

# Service gate (teesra module): seedhi call par bhi Bot-India band.
# Mock permitted KE; asal permitted list aaj khali hai.
svc = SubscriptionService(
    country_gate=CountryAccessGate(permitted_bot_countries={"KE"}))
KE = {"country": "KE", "country_source": "kyc_record"}
now = time.time()
d = svc.activate("c1", "india_paper_30d", "pay_1", 141, "INR", verified=True, now=now)
check("india paper seedhi call BLOCK", not d.allowed)
d = svc.activate("c1", "bot_1m", "pay_1", 72, "USD", verified=True, now=now,
                 country="IN", country_source="server_record")
check("Bot-India activation BLOCK", not d.allowed)
d = svc.activate("c1", "bot_15d", "pay_1", 36, "USD", verified=False, now=now, **KE)
check("verify bina activation band", not d.allowed)
d = svc.activate("c1", "bot_15d", "pay_1", 36, "USD", verified=True, now=now, **KE)
check("KE KYC verified activation", d.allowed and svc.status("c1", now)["active"])
d = svc.activate("c1", "bot_15d", "pay_1", 36, "USD", verified=True, now=now, **KE)
check("duplicate payment roka", not d.allowed)
d = svc.activate("c2", "bot_1m", "pay_2", 59, "USD", verified=True, now=now, **KE)
check("galat amount roka (purana $59)", not d.allowed)
d = svc.activate("c2", "bot_1m", "pay_2", 72, "USD", verified=True, now=now, **KE)
check("Bot 1M $72 activation", d.allowed)
check("expiry baad inactive", not svc.status("c2", now + 31 * 86400)["active"])
check("paper gate free trial", svc.auto_gate("koi", "paper", now).allowed)
check("demo gate subscription bina band",
      not svc.auto_gate("koi", "demo", now).allowed)
check("demo gate active plan se khula", svc.auto_gate("c2", "demo", now).allowed)
check("live auto_gate hamesha DISABLED",
      svc.auto_gate("c2", "live", now).status == "DISABLED")
svc.refund("c2")
check("refund baad gate band", not svc.auto_gate("c2", "demo", now).allowed)

# Backend router (12 Dec gate: Bot-KE mock permitted, India band)
be = Backend(country_gate=CountryAccessGate(permitted_bot_countries={"KE"}))
_, _reg = be.dispatch("POST", "/auth/register",
                      {"email": "u1@example.com", "password": "demo-pass-123"},
                      server_context={"product": "BOT", "country": "KE",
                                      "country_source": "kyc_record"})
_u1 = _reg["customer_id"]
s, r = be.dispatch("POST", "/subscription/activate",
                   {"customer_id": _u1, "plan_id": "bot_15d",
                    "payment_id": "pay_9", "amount": 36, "currency": "USD",
                    "verified": True})
check("backend activation 200", s == 200 and r["ok"])
s, r = be.dispatch("GET", f"/subscription/status?customer_id={_u1}")
check("backend status active", r["active"])
s, r = be.dispatch("POST", "/consent", {"customer_id": _u1})
check("backend consent", s == 200 and r["consent"] == "granted")
s, r = be.dispatch("POST", "/auto/toggle", {"customer_id": _u1, "on": True})
check("backend auto ON paper", s == 200 and r["auto_on"])
s, r = be.dispatch(
    "POST", "/signal",
    {"customer_id": _u1, "instrument": "XAU_USD",
     "direction": "UP", "entry_price": 2650.0},
    server_context={"market_snapshot": MarketSnapshot(
        "XAU_USD", 2650.0, time.time(), "paper_simulation", True)})
check("backend signal paper order",
      s == 200 and r.get("status") == "FILLED_PAPER")
s, r = be.dispatch("GET", f"/monitoring?customer_id={_u1}")
check("backend monitoring", s == 200 and "pnl" in r)
s, r = be.dispatch("POST", "/auto/kill", {"customer_id": _u1})
check("backend kill switch", s == 200 and r["kill_switch"] == "engaged")
s, r = be.dispatch("GET", f"/order-log?customer_id={_u1}")
check("backend order log", s == 200 and "history" in r)
s, r = be.dispatch("GET", "/nahi-hai")
check("backend 404", s == 404)

print(f"\n{PASS} PASS / {FAIL} FAIL")
sys.exit(1 if FAIL else 0)

"""Phase 1 Paper seva test — 12 Dec 2026.

Paper Trading + 15din/1/3/6/12 mahine subscription + customer login,
consent, activation + har graahak alag record. Ye sab MOCK/in-memory
hai: asal server deploy nahi, asal order nahi, Live DISABLED.
"""
import time
import unittest

from integrations.backend import Backend, PAPER_DISCLAIMER
from integrations.country_access import CountryAccessGate
from integrations.market_data import MarketSnapshot

BOT_KE = {"product": "BOT", "country": "KE",
          "country_source": "kyc_record"}


def bot_backend():
    # Mock permitted KE; asal permitted list aaj khali hai.
    return Backend(country_gate=CountryAccessGate(
        permitted_bot_countries={"KE"}))
from integrations.subscription import PLANS


class TestPhase1Plans(unittest.TestCase):
    def test_plan_durations_and_discount_math(self):
        expected = {"bot_15d": (15, 60, 36), "bot_1m": (30, 120, 72),
                    "bot_3m": (90, 300, 180), "bot_6m": (180, 520, 312),
                    "bot_12m": (365, 900, 540)}
        for pid, (days, base, price) in expected.items():
            plan = PLANS[pid]
            self.assertEqual(plan["days"], days, pid)
            self.assertEqual(plan["base_usd"], base, pid)
            self.assertEqual(plan["price_usd"], price, pid)
            self.assertAlmostEqual(price, base * 0.6, places=2, msg=pid)
        self.assertEqual(PLANS["india_paper_30d"]["price_inr"], 141)

    def test_15d_plan_paper_demo_only_no_live(self):
        self.assertEqual(PLANS["bot_15d"]["modes"], ("paper", "demo"))

    def test_plans_endpoint_with_paper_label(self):
        status, body = Backend().dispatch("GET", "/plans")
        self.assertEqual(status, 200)
        # india_paper_30d public list se bahar hai (Bot India band);
        # blocked_plans mein BLOCK label ke saath aata hai.
        self.assertEqual([p["plan_id"] for p in body["plans"]],
                         ["bot_15d", "bot_1m", "bot_3m", "bot_6m",
                          "bot_12m"])
        self.assertEqual(body["blocked_plans"][0]["plan_id"],
                         "india_paper_30d")
        self.assertEqual(body["blocked_plans"][0]["status"], "BLOCKED")
        self.assertIn("asal trading NAHI", body["paper_disclaimer"])
        self.assertEqual(body["live_status"], "DISABLED")


class TestPhase1Flow(unittest.TestCase):
    def _customer(self, be, email):
        status, body = be.dispatch("POST", "/auth/register",
                                   {"email": email,
                                    "password": "test-pass-123"},
                                   server_context=BOT_KE)
        self.assertEqual(status, 201)
        cid = body["customer_id"]
        status, body = be.dispatch("POST", "/auth/login",
                                   {"email": email, "password": "test-pass-123"})
        self.assertEqual(status, 200)
        return cid, body["session_token"]

    def test_login_consent_activation_paper_flow(self):
        be = bot_backend()
        cid, token = self._customer(be, "phase1@example.com")
        # Bina verify activation band
        status, _ = be.dispatch("POST", "/subscription/activate",
                                {"customer_id": cid, "plan_id": "bot_15d",
                                 "payment_id": "pay-unverified", "amount": 36,
                                 "currency": "USD", "verified": False})
        self.assertEqual(status, 403)
        # Verified 15-din activation
        status, body = be.dispatch("POST", "/subscription/activate",
                                   {"customer_id": cid, "plan_id": "bot_15d",
                                    "payment_id": "pay-phase1-1", "amount": 36,
                                    "currency": "USD", "verified": True})
        self.assertEqual(status, 200)
        # Consent + Auto ON + paper signal
        status, body = be.dispatch("POST", "/consent",
                                   {"customer_id": cid, "action": "grant",
                                    "terms_version": "phase1-v1"})
        self.assertEqual(body["consent"], "granted")
        status, _ = be.dispatch("POST", "/auto/toggle",
                                {"customer_id": cid, "on": True})
        self.assertEqual(status, 200)
        status, body = be.dispatch(
            "POST", "/signal",
            {"customer_id": cid, "instrument": "XAU_USD",
             "direction": "UP", "entry_price": 2650, "product": "forex"},
            server_context={"market_snapshot": MarketSnapshot(
                "XAU_USD", 2650.0, time.time(), "paper_simulation", True)})
        self.assertEqual(status, 200)
        self.assertEqual(body["status"], "FILLED_PAPER")
        # Dashboard paper label sahit
        status, body = be.dispatch("GET", f"/dashboard?session_token={token}")
        self.assertEqual(status, 200)
        self.assertEqual(body["paper_disclaimer"], PAPER_DISCLAIMER)
        self.assertEqual(body["live_status"], "DISABLED")
        self.assertTrue(body["subscription"]["active"])

    def test_each_customer_separate_record(self):
        be = bot_backend()
        cid_a, token_a = self._customer(be, "a@example.com")
        cid_b, token_b = self._customer(be, "b@example.com")
        self.assertNotEqual(cid_a, cid_b)
        be.dispatch("POST", "/subscription/activate",
                    {"customer_id": cid_a, "plan_id": "bot_15d",
                     "payment_id": "pay-a-36", "amount": 36,
                     "currency": "USD", "verified": True})
        # A ka record A ke session se; B ka record B ke session se
        _, rec_a = be.dispatch("GET", f"/customer/record?session_token={token_a}")
        _, rec_b = be.dispatch(
            "GET", f"/customer/record?session_token={token_b}&customer_id={cid_a}")
        self.assertEqual(rec_a["customer_id"], cid_a)
        self.assertTrue(rec_a["subscription"]["active"])
        # B dusre ka customer_id dekar bhi sirf apna record dekhta hai
        self.assertEqual(rec_b["customer_id"], cid_b)
        self.assertFalse(rec_b["subscription"]["active"])
        # Bina session record band
        status, _ = be.dispatch("GET", "/customer/record")
        self.assertEqual(status, 401)


if __name__ == "__main__":
    unittest.main()

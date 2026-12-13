"""SubscriptionService country gate test — teesra module, 12 Dec 2026.

Seedhi service call par bhi BOT+India activation/payment band hai.
Country sirf server/KYC record se, client_claim BLOCK, unknown BLOCK,
LIVE DISABLED. india_paper_30d public list se bahar, BLOCK label ke
saath. Sab MOCK/in-memory: koi network, secret, asal payment nahi.
"""
import time
import unittest

from integrations.backend import Backend
from integrations.country_access import CountryAccessGate
from integrations.subscription import (PLANS, SubscriptionService,
                                       blocked_plans, public_plans)

NOW = time.time()
KE_KYC = {"country": "KE", "country_source": "kyc_record"}


def ke_service():
    # Mock permitted KE; asal permitted list aaj khali hai.
    return SubscriptionService(
        country_gate=CountryAccessGate(permitted_bot_countries={"KE"}))


class TestDirectCallGate(unittest.TestCase):
    def test_india_paper_seedhi_call_block(self):
        d = SubscriptionService().activate(
            "c1", "india_paper_30d", "pay_1", 141, "INR",
            verified=True, now=NOW)
        self.assertFalse(d.allowed)
        self.assertIn("BLOCKED", " ".join(d.reasons))

    def test_india_paper_permitted_desh_se_bhi_block(self):
        # Plan khud band hai; KE record se bhi nahi khulega.
        d = ke_service().activate(
            "c1", "india_paper_30d", "pay_1", 141, "INR",
            verified=True, now=NOW, **KE_KYC)
        self.assertFalse(d.allowed)

    def test_bot_plan_india_server_record_block(self):
        d = ke_service().activate(
            "c1", "bot_1m", "pay_1", 72, "USD", verified=True, now=NOW,
            country="IN", country_source="server_record")
        self.assertFalse(d.allowed)
        self.assertIn("India mein band", " ".join(d.reasons))

    def test_client_claim_block(self):
        d = ke_service().activate(
            "c1", "bot_1m", "pay_1", 72, "USD", verified=True, now=NOW,
            country="KE", country_source="client_claim")
        self.assertFalse(d.allowed)

    def test_bina_country_block(self):
        d = ke_service().activate(
            "c1", "bot_1m", "pay_1", 72, "USD", verified=True, now=NOW)
        self.assertFalse(d.allowed)

    def test_unknown_country_block(self):
        d = ke_service().activate(
            "c1", "bot_1m", "pay_1", 72, "USD", verified=True, now=NOW,
            country="XX", country_source="kyc_record")
        self.assertFalse(d.allowed)

    def test_default_gate_par_ke_bhi_block(self):
        # Asal haalat: permitted list khali, isiliye KE bhi band.
        d = SubscriptionService().activate(
            "c1", "bot_1m", "pay_1", 72, "USD", verified=True, now=NOW,
            **KE_KYC)
        self.assertFalse(d.allowed)

    def test_location_mismatch_wait(self):
        d = ke_service().activate(
            "c1", "bot_1m", "pay_1", 72, "USD", verified=True, now=NOW,
            ip_country="KE", residence_country="IN", **KE_KYC)
        self.assertFalse(d.allowed)
        self.assertEqual(d.status, "WAIT")

    def test_permitted_ke_kyc_activation_allow(self):
        svc = ke_service()
        d = svc.activate("c1", "bot_1m", "pay_1", 72, "USD",
                         verified=True, now=NOW, **KE_KYC)
        self.assertTrue(d.allowed)
        st = svc.status("c1", NOW)
        self.assertTrue(st["active"])
        self.assertEqual(st["country"], "KE")
        self.assertEqual(st["country_source"], "kyc_record")
        self.assertEqual(st["live_status"], "DISABLED")

    def test_gate_baad_bhi_verify_duplicate_amount_jaanch(self):
        svc = ke_service()
        d = svc.activate("c1", "bot_1m", "pay_1", 72, "USD",
                         verified=False, now=NOW, **KE_KYC)
        self.assertFalse(d.allowed)
        d = svc.activate("c1", "bot_1m", "pay_1", 59, "USD",
                         verified=True, now=NOW, **KE_KYC)
        self.assertFalse(d.allowed)
        d = svc.activate("c1", "bot_1m", "pay_1", 72, "USD",
                         verified=True, now=NOW, **KE_KYC)
        self.assertTrue(d.allowed)
        d = svc.activate("c1", "bot_1m", "pay_1", 72, "USD",
                         verified=True, now=NOW, **KE_KYC)
        self.assertFalse(d.allowed)

    def test_live_auto_gate_hamesha_disabled(self):
        svc = ke_service()
        svc.activate("c1", "bot_1m", "pay_1", 72, "USD",
                     verified=True, now=NOW, **KE_KYC)
        d = svc.auto_gate("c1", "live", NOW)
        self.assertFalse(d.allowed)
        self.assertEqual(d.status, "DISABLED")


class TestPlansList(unittest.TestCase):
    def test_india_plan_record_barkarar_par_blocked(self):
        plan = PLANS["india_paper_30d"]
        self.assertEqual(plan["price_inr"], 141)
        self.assertEqual(plan["status"], "BLOCKED")
        self.assertFalse(plan["public"])

    def test_public_list_mein_india_nahi(self):
        ids = [p["plan_id"] for p in public_plans()]
        self.assertNotIn("india_paper_30d", ids)
        self.assertIn("bot_1m", ids)

    def test_blocked_list_label_reason(self):
        blocked = blocked_plans()
        self.assertEqual([b["plan_id"] for b in blocked],
                         ["india_paper_30d"])
        self.assertEqual(blocked[0]["status"], "BLOCKED")
        self.assertIn("likhit manzoori", blocked[0]["block_reason"])

    def test_backend_plans_endpoint(self):
        status, body = Backend().dispatch("GET", "/plans")
        self.assertEqual(status, 200)
        self.assertEqual([p["plan_id"] for p in body["plans"]],
                         ["bot_15d", "bot_1m", "bot_3m", "bot_6m",
                          "bot_12m"])
        self.assertEqual(body["blocked_plans"][0]["plan_id"],
                         "india_paper_30d")
        self.assertEqual(body["blocked_plans"][0]["status"], "BLOCKED")
        self.assertEqual(body["live_status"], "DISABLED")

    def test_backend_ke_activation_service_gate_sahit(self):
        be = Backend(country_gate=CountryAccessGate(
            permitted_bot_countries={"KE"}))
        _, reg = be.dispatch(
            "POST", "/auth/register",
            {"email": "ke@example.com", "password": "test-pass-123"},
            server_context={"product": "BOT", "country": "KE",
                            "country_source": "kyc_record"})
        cid = reg["customer_id"]
        status, body = be.dispatch(
            "POST", "/subscription/activate",
            {"customer_id": cid, "plan_id": "bot_15d",
             "payment_id": "pay-ke-1", "amount": 36, "currency": "USD",
             "verified": True, "country": "IN"})
        self.assertEqual(status, 200)
        self.assertTrue(body["ok"])
        self.assertEqual(be.subscriptions.status(cid)["country"], "KE")


if __name__ == "__main__":
    unittest.main()

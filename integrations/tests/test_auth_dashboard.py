"""Login/session/dashboard test — MOCK (in-memory), asal server nahi.

12 Dec country gate ke baad registration server_context (server record)
se hota hai: auth flow KGF-India par, subscription Bot-KE (mock
permitted) par. Bot-India raasta band hai (test_backend_country_gate).
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from integrations.backend import Backend  # noqa: E402
from integrations.country_access import CountryAccessGate  # noqa: E402

KGF_IN = {"product": "KGF", "country": "IN",
          "country_source": "server_record"}
BOT_KE = {"product": "BOT", "country": "KE",
          "country_source": "kyc_record"}


class TestAuthDashboard(unittest.TestCase):
    def setUp(self):
        self.b = Backend()

    def test_register_login_dashboard_logout_flow(self):
        s, r = self.b.dispatch("POST", "/auth/register",
                               {"email": "test@example.com",
                                "password": "demo-pass-123"},
                               server_context=KGF_IN)
        self.assertEqual(s, 201)
        cid = r["customer_id"]
        s, r = self.b.dispatch("POST", "/auth/login",
                               {"email": "test@example.com",
                                "password": "galat-password"})
        self.assertEqual(s, 401)
        s, r = self.b.dispatch("POST", "/auth/login",
                               {"email": "test@example.com",
                                "password": "demo-pass-123"})
        self.assertEqual(s, 200)
        token = r["session_token"]
        self.assertEqual(r["customer_id"], cid)
        s, r = self.b.dispatch("GET", f"/dashboard?session_token={token}")
        self.assertEqual(s, 200)
        self.assertEqual(r["live_status"], "DISABLED")
        self.assertEqual(r["mode"], "paper")
        s, r = self.b.dispatch("POST", "/auth/logout",
                               {"session_token": token})
        self.assertTrue(r["ok"])
        s, r = self.b.dispatch("GET", f"/dashboard?session_token={token}")
        self.assertEqual(s, 401)

    def test_duplicate_email_and_weak_password_blocked(self):
        self.b.dispatch("POST", "/auth/register",
                        {"email": "a@example.com", "password": "demo-pass-123"},
                        server_context=KGF_IN)
        s, _ = self.b.dispatch("POST", "/auth/register",
                               {"email": "a@example.com",
                                "password": "demo-pass-456"},
                               server_context=KGF_IN)
        self.assertEqual(s, 400)
        s, _ = self.b.dispatch("POST", "/auth/register",
                               {"email": "b@example.com", "password": "chhota"},
                               server_context=KGF_IN)
        self.assertEqual(s, 400)

    def test_password_plaintext_store_nahi(self):
        self.b.dispatch("POST", "/auth/register",
                        {"email": "c@example.com", "password": "demo-pass-123"},
                        server_context=KGF_IN)
        user = self.b.auth._users["c@example.com"]
        self.assertNotIn(b"demo-pass-123", user.password_hash)
        self.assertEqual(len(user.salt), 16)

    def test_subscription_activation_dashboard_mein(self):
        self.b = Backend(country_gate=CountryAccessGate(
            permitted_bot_countries={"KE"}))
        _, r = self.b.dispatch("POST", "/auth/register",
                               {"email": "d@example.com",
                                "password": "demo-pass-123"},
                               server_context=BOT_KE)
        cid = r["customer_id"]
        s, r = self.b.dispatch("POST", "/subscription/activate",
                               {"customer_id": cid, "plan_id": "bot_15d",
                                "payment_id": "pay_test_1", "amount": 36,
                                "currency": "USD", "verified": False})
        self.assertEqual(s, 403)
        s, r = self.b.dispatch("POST", "/subscription/activate",
                               {"customer_id": cid, "plan_id": "bot_15d",
                                "payment_id": "pay_test_1", "amount": 36,
                                "currency": "USD", "verified": True})
        self.assertEqual(s, 200)
        _, r = self.b.dispatch("POST", "/auth/login",
                               {"email": "d@example.com",
                                "password": "demo-pass-123"})
        s, r = self.b.dispatch("GET",
                               f"/dashboard?session_token={r['session_token']}")
        self.assertTrue(r["subscription"]["active"])
        self.assertEqual(r["subscription"]["plan"], "bot_15d")


if __name__ == "__main__":
    unittest.main()

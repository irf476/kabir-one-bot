"""Backend country gate test — asal request par Bot-India BLOCK.

Country/product sirf server_context (server/KYC record) se aata hai;
body mein client ka daava kabhi maanya nahi. Koi network/payment nahi,
verified=True sirf mock payment record hai.
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from integrations.backend import Backend  # noqa: E402
from integrations.country_access import CountryAccessGate  # noqa: E402


def ctx(product, country, source="server_record"):
    return {"product": product, "country": country,
            "country_source": source}


class TestBackendCountryGate(unittest.TestCase):
    def test_bot_india_registration_block(self):
        s, r = Backend().dispatch(
            "POST", "/auth/register",
            {"email": "in@example.com", "password": "demo-pass-123"},
            server_context=ctx("BOT", "IN"))
        self.assertEqual(s, 403)
        self.assertFalse(r["ok"])
        self.assertEqual(r["gate_status"], "BLOCK")
        self.assertEqual(r["live_status"], "DISABLED")

    def test_bot_india_payment_block(self):
        # India Paper plan bhi Bot product hai — payment raasta band.
        s, r = Backend().dispatch(
            "POST", "/subscription/activate",
            {"customer_id": "u-in", "plan_id": "india_paper_30d",
             "payment_id": "pay-in-1", "amount": 141, "currency": "INR",
             "verified": True},
            server_context=ctx("BOT", "IN", "kyc_record"))
        self.assertEqual(s, 403)
        self.assertEqual(r["gate_status"], "BLOCK")
        self.assertEqual(r["action"], "payment")

    def test_bot_unknown_country_block(self):
        for country in ("", "XX", "INDIA"):
            s, r = Backend().dispatch(
                "POST", "/auth/register",
                {"email": "u@example.com", "password": "demo-pass-123"},
                server_context=ctx("BOT", country))
            self.assertEqual(s, 403, country)
            self.assertEqual(r["gate_status"], "BLOCK", country)

    def test_client_claim_block_body_country_ignored(self):
        # Body mein KE ka daava, server record nahi — BLOCK.
        s, r = Backend().dispatch(
            "POST", "/auth/register",
            {"email": "c@example.com", "password": "demo-pass-123",
             "country": "KE", "product": "KGF",
             "country_source": "server_record"})
        self.assertEqual(s, 403)
        self.assertEqual(r["gate_status"], "BLOCK")
        # Server record IN hai, body KE bole to bhi server jeetega.
        s, r = Backend().dispatch(
            "POST", "/auth/register",
            {"email": "c2@example.com", "password": "demo-pass-123",
             "country": "KE"},
            server_context=ctx("BOT", "IN"))
        self.assertEqual(s, 403)
        self.assertEqual(r["country"], "IN")

    def test_kgf_hub_india_registration_pehle_jaisa(self):
        for product in ("KGF", "HUB"):
            b = Backend()
            s, r = b.dispatch(
                "POST", "/auth/register",
                {"email": f"{product.lower()}@example.com",
                 "password": "demo-pass-123"},
                server_context=ctx(product, "IN"))
            self.assertEqual(s, 201, product)
            self.assertIn("customer_id", r)

    def test_kgf_customer_bot_india_plan_payment_block(self):
        # KGF-IN customer bhi Bot India plan nahi le sakta (plan=BOT).
        b = Backend()
        _, r = b.dispatch("POST", "/auth/register",
                          {"email": "k@example.com",
                           "password": "demo-pass-123"},
                          server_context=ctx("KGF", "IN"))
        s, r = b.dispatch("POST", "/subscription/activate",
                          {"customer_id": r["customer_id"],
                           "plan_id": "india_paper_30d",
                           "payment_id": "pay-k-1", "amount": 141,
                           "currency": "INR", "verified": True})
        self.assertEqual(s, 403)
        self.assertEqual(r["product"], "BOT")
        self.assertEqual(r["country"], "IN")

    def test_bot_permitted_country_full_raasta(self):
        # Mock permitted KE: register -> consent -> payment -> auto.
        gate = CountryAccessGate(permitted_bot_countries={"KE"})
        b = Backend(country_gate=gate)
        s, r = b.dispatch("POST", "/auth/register",
                          {"email": "ke@example.com",
                           "password": "demo-pass-123"},
                          server_context=ctx("BOT", "KE", "kyc_record"))
        self.assertEqual(s, 201)
        cid = r["customer_id"]
        # Aage ke raaste registration ke server record se chalte hain,
        # body mein country dene ki zaroorat nahi.
        s, r = b.dispatch("POST", "/consent", {"customer_id": cid})
        self.assertEqual((s, r["consent"]), (200, "granted"))
        s, r = b.dispatch("POST", "/subscription/activate",
                          {"customer_id": cid, "plan_id": "bot_15d",
                           "payment_id": "pay-ke-1", "amount": 36,
                           "currency": "USD", "verified": True})
        self.assertEqual(s, 200)
        s, r = b.dispatch("POST", "/auto/toggle",
                          {"customer_id": cid, "on": True})
        self.assertEqual(s, 200)

    def test_bot_unpermitted_country_default_block(self):
        # Default gate: permitted list khali, KE bhi BLOCK.
        s, r = Backend().dispatch(
            "POST", "/auth/register",
            {"email": "ke2@example.com", "password": "demo-pass-123"},
            server_context=ctx("BOT", "KE"))
        self.assertEqual(s, 403)
        self.assertEqual(r["gate_status"], "BLOCK")

    def test_live_signal_hamesha_disabled(self):
        gate = CountryAccessGate(permitted_bot_countries={"KE"})
        b = Backend(country_gate=gate)
        _, r = b.dispatch("POST", "/auth/register",
                          {"email": "live@example.com",
                           "password": "demo-pass-123"},
                          server_context=ctx("BOT", "KE"))
        s, r = b.dispatch("POST", "/signal",
                          {"customer_id": r["customer_id"], "mode": "live",
                           "instrument": "XAU_USD", "direction": "UP",
                           "entry_price": 2650})
        self.assertEqual(s, 403)
        self.assertEqual(r["gate_status"], "DISABLED")
        self.assertEqual(r["live_status"], "DISABLED")

    def test_safety_raaste_hamesha_khule(self):
        # Revoke / Auto OFF / Kill gate se nahi rukte.
        b = Backend()
        s, r = b.dispatch("POST", "/consent",
                          {"customer_id": "koi", "action": "revoke"})
        self.assertEqual((s, r["consent"]), (200, "revoked"))
        s, _ = b.dispatch("POST", "/auto/toggle",
                          {"customer_id": "koi", "on": False})
        self.assertEqual(s, 200)
        s, r = b.dispatch("POST", "/auto/kill", {"customer_id": "koi"})
        self.assertEqual((s, r["kill_switch"]), (200, "engaged"))


if __name__ == "__main__":
    unittest.main()

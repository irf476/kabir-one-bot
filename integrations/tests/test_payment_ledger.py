"""Central Payment Ledger + webhook + reconciliation test (Step 102).

Sab MOCK/in-memory hai: asal gateway call nahi, asal payment nahi,
secret sirf test ka nakli shabd hai aur kahin store nahi hota.
Mock permitted KE sirf test ke liye hai; asal permitted list aaj
khali hai, BOT+India hamesha BLOCK, LIVE DISABLED.
"""
import hashlib
import hmac
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from integrations.core import ALLOW, BLOCK, WAIT  # noqa: E402
from integrations.country_access import CountryAccessGate  # noqa: E402
from integrations.payment_ledger import (  # noqa: E402
    FAILED, PENDING, REFUNDED, REVIEW, VERIFIED, PaymentLedger,
    verify_webhook_signature)
from integrations.subscription import SubscriptionService  # noqa: E402

SECRET = "mock-test-secret-not-real"
KE_GATE = CountryAccessGate(permitted_bot_countries={"KE"})


def signed(payload, secret=SECRET):
    raw = json.dumps(payload).encode()
    sig = hmac.new(secret.encode(), raw, hashlib.sha256).hexdigest()
    return raw, sig


def bot_order(ledger, order_id="ORD-BOT-1", amount=72, currency="USD"):
    d = ledger.register_order(order_id, "BOT", amount, currency,
                              customer_id="cust-ke-1", country="KE",
                              country_source="kyc_record")
    assert d.allowed, d.reasons
    return d


def bot_payload(**over):
    payload = {"event": "payment.captured", "order_id": "ORD-BOT-1",
               "payment_id": "pay_bot_1", "amount": 72, "currency": "USD",
               "project": "BOT", "customer_id": "cust-ke-1",
               "country": "KE", "country_source": "kyc_record"}
    payload.update(over)
    return payload


class TestOrderRegistryAndCountryGate(unittest.TestCase):
    def test_kgf_hub_india_order_allow(self):
        ledger = PaymentLedger()
        self.assertTrue(ledger.register_order(
            "O-K1", "KGF", 99, "INR", country="IN",
            country_source="server_record").allowed)
        self.assertTrue(ledger.register_order(
            "O-H1", "HUB", 4999, "INR", country="IN",
            country_source="server_record").allowed)

    def test_bot_india_order_block(self):
        ledger = PaymentLedger(country_gate=KE_GATE)
        d = ledger.register_order("O-B1", "BOT", 72, "USD", country="IN",
                                  country_source="kyc_record")
        self.assertEqual(d.status, BLOCK)

    def test_bot_default_gate_kahin_allow_nahi(self):
        ledger = PaymentLedger()  # asal haalat: permitted list khali
        d = ledger.register_order("O-B2", "BOT", 72, "USD", country="KE",
                                  country_source="kyc_record")
        self.assertEqual(d.status, BLOCK)

    def test_bot_india_payment_entry_block(self):
        ledger = PaymentLedger(country_gate=KE_GATE)
        d, entry = ledger.record_payment(
            "O-X", "pay_in_1", 141, "INR", project="BOT", country="IN",
            country_source="kyc_record")
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(entry)
        self.assertIsNone(ledger.entry("pay_in_1"))

    def test_client_claim_country_block(self):
        ledger = PaymentLedger(country_gate=KE_GATE)
        d, entry = ledger.record_payment(
            "O-X", "pay_cc_1", 72, "USD", project="BOT", country="KE",
            country_source="client_claim")
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(entry)

    def test_duplicate_order_and_unknown_project_block(self):
        ledger = PaymentLedger()
        ledger.register_order("O-K1", "KGF", 99, "INR", country="IN",
                              country_source="server_record")
        self.assertEqual(ledger.register_order(
            "O-K1", "KGF", 99, "INR", country="IN",
            country_source="server_record").status, BLOCK)
        self.assertEqual(ledger.register_order(
            "O-Z1", "XYZ", 99, "INR", country="IN",
            country_source="server_record").status, BLOCK)


class TestWebhookSignature(unittest.TestCase):
    def setUp(self):
        self.ledger = PaymentLedger(country_gate=KE_GATE)
        bot_order(self.ledger)

    def test_sahi_signature_verified(self):
        raw, sig = signed(bot_payload())
        d, entry = self.ledger.handle_webhook(raw, sig, SECRET)
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(entry.status, VERIFIED)
        self.assertEqual(entry.project, "BOT")
        self.assertEqual(entry.source, "webhook")

    def test_galat_signature_block_entry_nahi(self):
        raw, _ = signed(bot_payload())
        d, entry = self.ledger.handle_webhook(raw, "0" * 64, SECRET)
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(entry)
        self.assertIsNone(self.ledger.entry("pay_bot_1"))

    def test_body_badla_signature_block(self):
        raw, sig = signed(bot_payload())
        tampered = raw.replace(b"72", b"7200")
        d, entry = self.ledger.handle_webhook(tampered, sig, SECRET)
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(entry)

    def test_signature_helper_prefix_aur_khali_secret(self):
        raw, sig = signed(bot_payload())
        self.assertTrue(verify_webhook_signature(raw, "sha256=" + sig, SECRET))
        self.assertFalse(verify_webhook_signature(raw, sig, ""))
        self.assertFalse(verify_webhook_signature(raw, sig, "galat-secret"))

    def test_body_verified_field_nazarandaaz(self):
        # Payload mein verified=True likha hai, lekin signature galat hai.
        raw, _ = signed(bot_payload(verified=True))
        d, entry = self.ledger.handle_webhook(raw, "f" * 64, SECRET)
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(entry)

    def test_pending_failed_event_status(self):
        raw, sig = signed(bot_payload(event="payment.pending",
                                      payment_id="pay_p"))
        _, entry = self.ledger.handle_webhook(raw, sig, SECRET)
        self.assertEqual(entry.status, PENDING)
        raw, sig = signed(bot_payload(event="payment.failed",
                                      payment_id="pay_f"))
        _, entry = self.ledger.handle_webhook(raw, sig, SECRET)
        self.assertEqual(entry.status, FAILED)


class TestMismatchReview(unittest.TestCase):
    def setUp(self):
        self.ledger = PaymentLedger(country_gate=KE_GATE)
        bot_order(self.ledger)

    def test_amount_mismatch_review_verified_nahi(self):
        raw, sig = signed(bot_payload(amount=70))
        d, entry = self.ledger.handle_webhook(raw, sig, SECRET)
        self.assertEqual(d.status, WAIT)
        self.assertEqual(entry.status, REVIEW)

    def test_currency_mismatch_review(self):
        raw, sig = signed(bot_payload(currency="EUR"))
        _, entry = self.ledger.handle_webhook(raw, sig, SECRET)
        self.assertEqual(entry.status, REVIEW)

    def test_project_mismatch_review(self):
        # KGF payment BOT order par verified nahi hoga.
        raw, sig = signed(bot_payload(project="KGF", country="IN",
                                      country_source="server_record"))
        _, entry = self.ledger.handle_webhook(raw, sig, SECRET)
        self.assertEqual(entry.status, REVIEW)

    def test_unknown_order_review(self):
        raw, sig = signed(bot_payload(order_id="ORD-NAHI-HAI"))
        _, entry = self.ledger.handle_webhook(raw, sig, SECRET)
        self.assertEqual(entry.status, REVIEW)

    def test_manual_verified_daava_review(self):
        d, entry = self.ledger.record_payment(
            "ORD-BOT-1", "pay_manual", 72, "USD", project="BOT",
            status=VERIFIED, verified=True, customer_id="cust-ke-1",
            country="KE", country_source="kyc_record")
        self.assertEqual(entry.status, REVIEW)
        self.assertNotEqual(d.status, ALLOW)


class TestDuplicateIdempotent(unittest.TestCase):
    def setUp(self):
        self.ledger = PaymentLedger(country_gate=KE_GATE)
        bot_order(self.ledger)
        raw, sig = signed(bot_payload())
        self.ledger.handle_webhook(raw, sig, SECRET)

    def test_wahi_payload_dobara_block_ek_entry(self):
        raw, sig = signed(bot_payload())
        d, entry = self.ledger.handle_webhook(raw, sig, SECRET)
        self.assertEqual(d.status, BLOCK)
        self.assertEqual(entry.status, VERIFIED)
        self.assertEqual(len(self.ledger.entries("BOT")), 1)

    def test_alag_amount_duplicate_conflict_purani_surakshit(self):
        raw, sig = signed(bot_payload(amount=7200))
        d, entry = self.ledger.handle_webhook(raw, sig, SECRET)
        self.assertEqual(d.status, BLOCK)
        self.assertEqual(float(entry.amount), 72.0)
        self.assertEqual(entry.status, VERIFIED)
        self.assertEqual(len(self.ledger.entries("BOT")), 1)


class TestActivationSirfVerifiedSe(unittest.TestCase):
    def setUp(self):
        self.ledger = PaymentLedger(country_gate=KE_GATE)
        self.subs = SubscriptionService(country_gate=KE_GATE)
        bot_order(self.ledger)

    def test_verified_entry_se_activation_allow(self):
        raw, sig = signed(bot_payload())
        self.ledger.handle_webhook(raw, sig, SECRET)
        d = self.ledger.activate_subscription(self.subs, "pay_bot_1", "bot_1m")
        self.assertTrue(d.allowed, d.reasons)
        self.assertTrue(self.subs.status("cust-ke-1")["active"])

    def test_body_verified_true_activation_nahi(self):
        self.ledger.record_payment(
            "ORD-BOT-1", "pay_manual", 72, "USD", project="BOT",
            status=PENDING, customer_id="cust-ke-1", country="KE",
            country_source="kyc_record")
        d = self.ledger.activate_subscription(
            self.subs, "pay_manual", "bot_1m", body_verified=True)
        self.assertEqual(d.status, BLOCK)
        self.assertFalse(self.subs.status("cust-ke-1")["active"])

    def test_entry_na_ho_activation_block(self):
        d = self.ledger.activate_subscription(
            self.subs, "pay_nahi", "bot_1m", body_verified=True)
        self.assertEqual(d.status, BLOCK)

    def test_kgf_payment_se_bot_activation_block(self):
        self.ledger.register_order("O-K1", "KGF", 99, "INR",
                                   customer_id="cust-in-1", country="IN",
                                   country_source="server_record")
        raw, sig = signed({"event": "payment.captured", "order_id": "O-K1",
                           "payment_id": "pay_kgf_1", "amount": 99,
                           "currency": "INR", "project": "KGF",
                           "customer_id": "cust-in-1", "country": "IN",
                           "country_source": "server_record"})
        _, entry = self.ledger.handle_webhook(raw, sig, SECRET)
        self.assertEqual(entry.status, VERIFIED)
        d = self.ledger.activate_subscription(self.subs, "pay_kgf_1", "bot_1m")
        self.assertEqual(d.status, BLOCK)


class TestRefundAurCommission(unittest.TestCase):
    def setUp(self):
        self.ledger = PaymentLedger(country_gate=KE_GATE)
        # HUB order, 15% commission slab (Home/Laundry/Repair).
        self.ledger.register_order(
            "O-H1", "HUB", 1000, "INR", customer_id="cust-in-1",
            country="IN", country_source="server_record",
            commission_rate="0.15")
        raw, sig = signed({"event": "payment.captured", "order_id": "O-H1",
                           "payment_id": "pay_hub_1", "amount": 1000,
                           "currency": "INR", "project": "HUB",
                           "customer_id": "cust-in-1", "country": "IN",
                           "country_source": "server_record"})
        _, self.entry = self.ledger.handle_webhook(raw, sig, SECRET)

    def test_verified_par_commission_bandha(self):
        self.assertEqual(float(self.entry.commission_amount), 150.0)

    def test_refund_commission_ulta_reconciliation(self):
        d, refund = self.ledger.record_refund("pay_hub_1", "ref_1", 1000)
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(refund.kind, "refund")
        self.assertEqual(refund.linked_payment_id, "pay_hub_1")
        self.assertEqual(float(refund.commission_amount), -150.0)
        self.assertEqual(self.ledger.entry("pay_hub_1").status, REFUNDED)
        rec = self.ledger.reconciliation("HUB")["HUB"]
        self.assertEqual(rec["verified_total"], 1000.0)
        self.assertEqual(rec["refund_total"], 1000.0)
        self.assertEqual(rec["net_total"], 0.0)
        self.assertEqual(rec["commission_net"], 0.0)

    def test_partial_refund_status_verified_rahta(self):
        d, _ = self.ledger.record_refund("pay_hub_1", "ref_p", 400)
        self.assertTrue(d.allowed)
        self.assertEqual(self.ledger.entry("pay_hub_1").status, VERIFIED)
        d, _ = self.ledger.record_refund("pay_hub_1", "ref_p2", 600)
        self.assertTrue(d.allowed)
        self.assertEqual(self.ledger.entry("pay_hub_1").status, REFUNDED)

    def test_refund_bina_verified_block(self):
        self.ledger.record_payment(
            "O-H1", "pay_pending", 1000, "INR", project="HUB",
            status=PENDING, country="IN", country_source="server_record")
        d, _ = self.ledger.record_refund("pay_pending", "ref_x", 1000)
        self.assertEqual(d.status, BLOCK)
        d, _ = self.ledger.record_refund("pay_nahi", "ref_y", 100)
        self.assertEqual(d.status, BLOCK)

    def test_over_refund_aur_duplicate_refund_block(self):
        d, _ = self.ledger.record_refund("pay_hub_1", "ref_big", 1001)
        self.assertEqual(d.status, BLOCK)
        self.ledger.record_refund("pay_hub_1", "ref_1", 500)
        d, _ = self.ledger.record_refund("pay_hub_1", "ref_1", 500)
        self.assertEqual(d.status, BLOCK)


class TestReconciliationAurAudit(unittest.TestCase):
    def test_teen_project_hisaab_alag(self):
        ledger = PaymentLedger(country_gate=KE_GATE)
        bot_order(ledger)
        ledger.register_order("O-K1", "KGF", 99, "INR", country="IN",
                              country_source="server_record")
        raw, sig = signed(bot_payload())
        ledger.handle_webhook(raw, sig, SECRET)
        raw, sig = signed({"event": "payment.captured", "order_id": "O-K1",
                           "payment_id": "pay_kgf_1", "amount": 99,
                           "currency": "INR", "project": "KGF",
                           "country": "IN",
                           "country_source": "server_record"})
        ledger.handle_webhook(raw, sig, SECRET)
        rec = ledger.reconciliation()
        self.assertEqual(rec["BOT"]["verified_total"], 72.0)
        self.assertEqual(rec["KGF"]["verified_total"], 99.0)
        self.assertEqual(rec["HUB"]["entries"], 0)
        self.assertEqual(rec["HUB"]["net_total"], 0.0)

    def test_audit_har_badlav_secret_bina(self):
        ledger = PaymentLedger(country_gate=KE_GATE)
        bot_order(ledger)
        raw, sig = signed(bot_payload())
        ledger.handle_webhook(raw, sig, SECRET)
        ledger.handle_webhook(raw, "0" * 64, SECRET)          # galat sig
        ledger.handle_webhook(raw, sig, SECRET)               # duplicate
        ledger.record_refund("pay_bot_1", "ref_1", 72)
        events = [row["event"] for row in ledger.audit_log()]
        for expected in ("order_registered", "payment_recorded",
                         "webhook_signature_blocked",
                         "duplicate_payment_blocked", "refund_recorded"):
            self.assertIn(expected, events)
        blob = json.dumps(ledger.audit_log())
        self.assertNotIn(SECRET, blob)
        self.assertNotIn(sig, blob)


if __name__ == "__main__":
    unittest.main()

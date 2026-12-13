"""Central Order + Booking + Entitlement test (Step 103).

Sab MOCK/in-memory hai: asal payment nahi, secret sirf test ka
nakli shabd hai. Mock permitted KE sirf test ke liye hai; asal
permitted list aaj khali hai, BOT+India hamesha BLOCK.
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
from integrations.order_engine import (  # noqa: E402
    ASSIGNED, CANCELLED, COMPLETED, CONFIRMED, IN_PROGRESS, NEW,
    PAYMENT_PENDING, PAYMENT_REVIEW, REFUND_PENDING, REFUNDED,
    OrderEngine)
from integrations.payment_ledger import PaymentLedger  # noqa: E402

SECRET = "mock-test-secret-not-real"
KE_GATE = CountryAccessGate(permitted_bot_countries={"KE"})
T0 = 1_700_000_000.0
DAY = 86400.0


def engine(gate=None):
    return OrderEngine(ledger=PaymentLedger(country_gate=gate or KE_GATE))


def kgf_order(eng, order_id="ORD-K1", amount=99, customer="cust-in-1"):
    d, order = eng.create_order(
        order_id, "KGF", amount, "INR", customer_id=customer,
        country="IN", country_source="server_record", item_id="entry-99",
        now=T0)
    assert d.allowed, d.reasons
    return order


def bot_order(eng, order_id="ORD-B1", amount=72, customer="cust-ke-1"):
    d, order = eng.create_order(
        order_id, "BOT", amount, "USD", customer_id=customer,
        country="KE", country_source="kyc_record", item_id="bot-1m",
        now=T0)
    assert d.allowed, d.reasons
    return order


def pay_verified(eng, order, payment_id="pay_1", amount=None, **over):
    """Sahi signature wala mock webhook -> ledger VERIFIED entry."""
    payload = {"event": "payment.captured", "order_id": order.order_id,
               "payment_id": payment_id,
               "amount": float(order.amount) if amount is None else amount,
               "currency": order.currency, "project": order.project,
               "customer_id": order.customer_id, "country": order.country,
               "country_source": order.country_source}
    payload.update(over)
    raw = json.dumps(payload).encode()
    sig = hmac.new(SECRET.encode(), raw, hashlib.sha256).hexdigest()
    d, entry = eng.ledger.handle_webhook(raw, sig, SECRET, now=T0)
    return d, entry


def confirmed_bot(eng, order_id="ORD-B1", payment_id="pay_1", days=30):
    order = bot_order(eng, order_id)
    eng.begin_payment(order_id, now=T0)
    pay_verified(eng, order, payment_id)
    d, order = eng.confirm_order(order_id, payment_id,
                                 entitlement_days=days, now=T0)
    assert d.allowed, d.reasons
    return order


class TestCreateAndCountryGate(unittest.TestCase):
    def test_kgf_hub_india_order_allow_new(self):
        eng = engine()
        self.assertEqual(kgf_order(eng).state, NEW)
        d, order = eng.create_order(
            "ORD-H1", "HUB", 4999, "INR", customer_id="cust-in-2",
            country="IN", country_source="server_record",
            item_id="dukaan-setup", now=T0)
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(order.state, NEW)

    def test_bot_india_order_block_banta_hi_nahi(self):
        eng = engine()
        d, order = eng.create_order(
            "ORD-BX", "BOT", 72, "USD", customer_id="cust-in-1",
            country="IN", country_source="kyc_record", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(order)
        self.assertIsNone(eng.order("ORD-BX"))

    def test_bot_unknown_country_block(self):
        eng = engine()
        d, _ = eng.create_order(
            "ORD-BX", "BOT", 72, "USD", customer_id="c1", country="ZZ",
            country_source="kyc_record", now=T0)
        self.assertEqual(d.status, BLOCK)
        d, _ = eng.create_order(
            "ORD-BY", "BOT", 72, "USD", customer_id="c1", country="",
            country_source="kyc_record", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_client_claim_block_kgf_india_bhi(self):
        eng = engine()
        d, order = eng.create_order(
            "ORD-KX", "KGF", 99, "INR", customer_id="c1", country="IN",
            country_source="client_claim", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(order)

    def test_bot_default_gate_kahin_allow_nahi(self):
        eng = OrderEngine()  # asal haalat: permitted list khali
        d, _ = eng.create_order(
            "ORD-B1", "BOT", 72, "USD", customer_id="c1", country="KE",
            country_source="kyc_record", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_unknown_project_aur_galat_amount_block(self):
        eng = engine()
        d, _ = eng.create_order(
            "O1", "XYZ", 99, "INR", customer_id="c1", country="IN",
            country_source="server_record", now=T0)
        self.assertEqual(d.status, BLOCK)
        d, _ = eng.create_order(
            "O2", "KGF", -99, "INR", customer_id="c1", country="IN",
            country_source="server_record", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_duplicate_order_id_idempotent(self):
        eng = engine()
        first = kgf_order(eng)
        d, again = eng.create_order(
            "ORD-K1", "KGF", 99, "INR", customer_id="cust-in-1",
            country="IN", country_source="server_record", now=T0)
        self.assertTrue(d.allowed, d.reasons)
        self.assertIs(again, first)
        self.assertEqual(len(eng.orders()), 1)

    def test_duplicate_order_alag_detail_conflict_block(self):
        eng = engine()
        first = kgf_order(eng)
        d, again = eng.create_order(
            "ORD-K1", "KGF", 199, "INR", customer_id="cust-in-1",
            country="IN", country_source="server_record", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertIs(again, first)
        self.assertEqual(float(first.amount), 99.0)


class TestStateMachine(unittest.TestCase):
    def test_new_se_completed_galat_block_state_waisa(self):
        eng = engine()
        order = kgf_order(eng)
        d, _ = eng.transition("ORD-K1", COMPLETED, now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertEqual(order.state, NEW)

    def test_generic_transition_se_confirmed_refunded_nahi(self):
        eng = engine()
        order = kgf_order(eng)
        eng.begin_payment("ORD-K1", now=T0)
        d, _ = eng.transition("ORD-K1", CONFIRMED, now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertEqual(order.state, PAYMENT_PENDING)
        d, _ = eng.transition("ORD-K1", REFUNDED, now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_unknown_state_block(self):
        eng = engine()
        kgf_order(eng)
        d, _ = eng.transition("ORD-K1", "SHIPPED", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_cancel_unpaid_allow_phir_terminal(self):
        eng = engine()
        order = kgf_order(eng)
        d, _ = eng.cancel("ORD-K1", now=T0)
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(order.state, CANCELLED)
        d, _ = eng.begin_payment("ORD-K1", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertEqual(order.state, CANCELLED)

    def test_hub_workflow_assigned_inprogress_completed(self):
        eng = engine()
        d, order = eng.create_order(
            "ORD-H1", "HUB", 4999, "INR", customer_id="cust-in-2",
            country="IN", country_source="server_record", now=T0)
        eng.begin_payment("ORD-H1", now=T0)
        pay_verified(eng, order, "pay_h1")
        d, _ = eng.confirm_order("ORD-H1", "pay_h1", now=T0)
        self.assertTrue(d.allowed, d.reasons)
        # HUB seedha COMPLETED nahi ja sakta, assign lazmi hai.
        d, _ = eng.transition("ORD-H1", COMPLETED, now=T0)
        self.assertEqual(d.status, BLOCK)
        d, _ = eng.transition("ORD-H1", ASSIGNED, now=T0)
        self.assertEqual(d.status, BLOCK)  # assignee bina nahi
        d, _ = eng.transition("ORD-H1", ASSIGNED,
                              assignee_id="vendor-7", now=T0)
        self.assertTrue(d.allowed, d.reasons)
        d, _ = eng.transition("ORD-H1", IN_PROGRESS, now=T0)
        self.assertTrue(d.allowed, d.reasons)
        d, _ = eng.transition("ORD-H1", COMPLETED, now=T0)
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(order.state, COMPLETED)

    def test_kgf_bot_assigned_block_workflow_alag(self):
        eng = engine()
        kgf = kgf_order(eng)
        eng.begin_payment("ORD-K1", now=T0)
        pay_verified(eng, kgf, "pay_k1")
        eng.confirm_order("ORD-K1", "pay_k1", now=T0)
        d, _ = eng.transition("ORD-K1", ASSIGNED,
                              assignee_id="vendor-7", now=T0)
        self.assertEqual(d.status, BLOCK)
        d, _ = eng.transition("ORD-K1", COMPLETED, now=T0)
        self.assertTrue(d.allowed, d.reasons)

        bot = confirmed_bot(eng)
        d, _ = eng.transition("ORD-B1", ASSIGNED,
                              assignee_id="vendor-7", now=T0)
        self.assertEqual(d.status, BLOCK)
        d, _ = eng.transition("ORD-B1", IN_PROGRESS, now=T0)
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(bot.state, IN_PROGRESS)


class TestConfirmSirfVerifiedSe(unittest.TestCase):
    def test_confirm_bina_payment_block(self):
        eng = engine()
        order = bot_order(eng)
        eng.begin_payment("ORD-B1", now=T0)
        d, _ = eng.confirm_order("ORD-B1", "pay_gayab", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertEqual(order.state, PAYMENT_PENDING)

    def test_body_verified_true_kaafi_nahi(self):
        eng = engine()
        order = bot_order(eng)
        eng.begin_payment("ORD-B1", now=T0)
        d, _ = eng.confirm_order("ORD-B1", "pay_gayab",
                                 body_verified=True, now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertEqual(order.state, PAYMENT_PENDING)

    def test_new_se_seedha_confirm_block(self):
        eng = engine()
        order = bot_order(eng)
        pay_verified(eng, order, "pay_1")
        d, _ = eng.confirm_order("ORD-B1", "pay_1", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertEqual(order.state, NEW)

    def test_pending_payment_par_wait_confirm_nahi(self):
        eng = engine()
        order = bot_order(eng)
        eng.begin_payment("ORD-B1", now=T0)
        eng.ledger.record_payment(
            "ORD-B1", "pay_p", 72, "USD", project="BOT",
            customer_id="cust-ke-1", country="KE",
            country_source="kyc_record", now=T0)
        d, _ = eng.confirm_order("ORD-B1", "pay_p", now=T0)
        self.assertEqual(d.status, WAIT)
        self.assertEqual(order.state, PAYMENT_PENDING)

    def test_review_payment_par_payment_review_wait(self):
        eng = engine()
        order = bot_order(eng)
        eng.begin_payment("ORD-B1", now=T0)
        # Bina signature verified daava: ledger REVIEW dega.
        eng.ledger.record_payment(
            "ORD-B1", "pay_r", 72, "USD", project="BOT", status="verified",
            customer_id="cust-ke-1", country="KE",
            country_source="kyc_record", verified=True, now=T0)
        d, _ = eng.confirm_order("ORD-B1", "pay_r", now=T0)
        self.assertEqual(d.status, WAIT)
        self.assertEqual(order.state, PAYMENT_REVIEW)
        # Review se wapas payment pending ja sakta hai.
        d, _ = eng.begin_payment("ORD-B1", now=T0)
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(order.state, PAYMENT_PENDING)

    def test_verified_webhook_se_confirm_allow(self):
        eng = engine()
        order = confirmed_bot(eng)
        self.assertEqual(order.state, CONFIRMED)
        self.assertEqual(order.payment_id, "pay_1")
        self.assertEqual(order.valid_until, T0 + 30 * DAY)

    def test_doosre_order_ka_payment_block(self):
        eng = engine()
        confirmed_bot(eng)  # ORD-B1 / pay_1
        other = bot_order(eng, "ORD-B2", customer="cust-ke-2")
        eng.begin_payment("ORD-B2", now=T0)
        d, _ = eng.confirm_order("ORD-B2", "pay_1", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertEqual(other.state, PAYMENT_PENDING)

    def test_confirm_idempotent_wahi_payment_doosra_block(self):
        eng = engine()
        order = confirmed_bot(eng)
        d, _ = eng.confirm_order("ORD-B1", "pay_1", now=T0)
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(order.state, CONFIRMED)
        d, _ = eng.confirm_order("ORD-B1", "pay_doosra", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_cancel_confirmed_block_refund_raasta(self):
        eng = engine()
        order = confirmed_bot(eng)
        d, _ = eng.cancel("ORD-B1", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertEqual(order.state, CONFIRMED)


class TestEntitlement(unittest.TestCase):
    def test_access_confirm_se_pehle_band_baad_chalu(self):
        eng = engine()
        bot_order(eng)
        d = eng.check_access("cust-ke-1", "BOT", now=T0)
        self.assertEqual(d.status, BLOCK)
        eng.begin_payment("ORD-B1", now=T0)
        d = eng.check_access("cust-ke-1", "BOT", now=T0)
        self.assertEqual(d.status, BLOCK)
        order = eng.order("ORD-B1")
        pay_verified(eng, order, "pay_1")
        eng.confirm_order("ORD-B1", "pay_1", now=T0)
        d = eng.check_access("cust-ke-1", "BOT", now=T0)
        self.assertTrue(d.allowed, d.reasons)

    def test_expiry_par_access_band(self):
        eng = engine()
        confirmed_bot(eng, days=30)
        d = eng.check_access("cust-ke-1", "BOT", now=T0 + 29 * DAY)
        self.assertTrue(d.allowed, d.reasons)
        d = eng.check_access("cust-ke-1", "BOT", now=T0 + 30 * DAY)
        self.assertEqual(d.status, BLOCK)
        d = eng.check_access("cust-ke-1", "BOT", now=T0 + 90 * DAY)
        self.assertEqual(d.status, BLOCK)

    def test_refund_pending_par_access_band(self):
        eng = engine()
        confirmed_bot(eng)
        d, order = eng.request_refund("ORD-B1", now=T0)
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(order.state, REFUND_PENDING)
        d = eng.check_access("cust-ke-1", "BOT", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_ledger_refund_par_access_band_mark_refunded(self):
        eng = engine()
        order = confirmed_bot(eng)
        # Ledger mein refund, order abhi CONFIRMED: access phir bhi band.
        d, _ = eng.ledger.record_refund("pay_1", "ref_1", 72, now=T0)
        self.assertTrue(d.allowed, d.reasons)
        d = eng.check_access("cust-ke-1", "BOT", now=T0)
        self.assertEqual(d.status, BLOCK)
        eng.request_refund("ORD-B1", now=T0)
        d, _ = eng.mark_refunded("ORD-B1", "ref_1", now=T0)
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(order.state, REFUNDED)
        d, _ = eng.transition("ORD-B1", IN_PROGRESS, now=T0)
        self.assertEqual(d.status, BLOCK)  # terminal

    def test_partial_refund_par_bhi_access_band(self):
        eng = engine()
        confirmed_bot(eng)
        eng.ledger.record_refund("pay_1", "ref_p", 10, now=T0)
        d = eng.check_access("cust-ke-1", "BOT", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_mark_refunded_bina_ledger_saboot_block(self):
        eng = engine()
        order = confirmed_bot(eng)
        eng.request_refund("ORD-B1", now=T0)
        d, _ = eng.mark_refunded("ORD-B1", "ref_gayab", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertEqual(order.state, REFUND_PENDING)

    def test_doosra_customer_ya_project_access_nahi(self):
        eng = engine()
        confirmed_bot(eng)
        d = eng.check_access("cust-ke-2", "BOT", now=T0)
        self.assertEqual(d.status, BLOCK)
        d = eng.check_access("cust-ke-1", "KGF", now=T0)
        self.assertEqual(d.status, BLOCK)
        d = eng.check_access("cust-ke-2", "BOT", order_id="ORD-B1",
                             now=T0)
        self.assertEqual(d.status, BLOCK)


class TestAudit(unittest.TestCase):
    def test_audit_har_badlav_secret_bina(self):
        eng = engine()
        order = confirmed_bot(eng)
        eng.transition("ORD-B1", IN_PROGRESS, now=T0)
        eng.transition("ORD-B1", ASSIGNED, assignee_id="v1", now=T0)
        eng.request_refund("ORD-B1", now=T0)
        events = [row["event"] for row in eng.audit_log()]
        self.assertIn("order_created", events)
        self.assertIn("order_state_changed", events)
        self.assertIn("transition_blocked", events)
        blob = repr(eng.audit_log())
        self.assertNotIn(SECRET, blob)
        self.assertNotIn("signature", blob.lower())
        self.assertEqual(order.state, REFUND_PENDING)


if __name__ == "__main__":
    unittest.main()

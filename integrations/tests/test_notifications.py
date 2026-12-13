"""Notification + Follow-up + Entitlement jod test (Step 104).

Sab MOCK/in-memory hai: asal message nahi jaata, network nahi,
payment nahi. Mock permitted KE sirf test ke liye hai; asal
permitted list aaj khali hai, BOT+India marketing hamesha BLOCK.
"""
import hashlib
import hmac
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from integrations.core import ALLOW, BLOCK  # noqa: E402
from integrations.country_access import CountryAccessGate  # noqa: E402
from integrations.notifications import (  # noqa: E402
    BLOCKED, FAILED, QUEUED, SENT, EntitlementBridge,
    NotificationService)
from integrations.order_engine import OrderEngine  # noqa: E402
from integrations.payment_ledger import PaymentLedger  # noqa: E402
from integrations.subscription import SubscriptionService  # noqa: E402

SECRET = "test-secret-demo-only"
KE_GATE = CountryAccessGate(permitted_bot_countries={"KE"})
T0 = 1_700_000_000.0
DAY = 86400.0


def svc(gate=None):
    return NotificationService(country_gate=gate or KE_GATE)


def kgf_marketing(service, customer="cust-in-1", now=T0):
    return service.queue_message(
        customer, "KGF", "kgf_offer_update", {"name": "Asha"},
        country="IN", country_source="server_record", now=now)


class TestTemplate(unittest.TestCase):
    def test_approved_transactional_queue(self):
        s = svc()
        d, rec = s.queue_message(
            "cust-in-1", "KGF", "kgf_order_confirmed",
            {"name": "Asha", "order_id": "ORD-K1"},
            country="IN", country_source="server_record", now=T0)
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(rec.status, QUEUED)
        self.assertIn("ORD-K1", rec.rendered)

    def test_unknown_template_free_text_block_record_banta(self):
        s = svc()
        d, rec = s.queue_message(
            "cust-in-1", "KGF", "mera_free_text", {"name": "Asha"},
            country="IN", country_source="server_record", now=T0)
        self.assertFalse(d.allowed)
        self.assertEqual(rec.status, BLOCKED)
        self.assertEqual(len(s.records()), 1)

    def test_project_mismatch_template_block(self):
        s = svc()
        d, rec = s.queue_message(
            "cust-in-1", "HUB", "kgf_order_confirmed",
            {"name": "Asha", "order_id": "ORD-1"},
            country="IN", country_source="server_record", now=T0)
        self.assertFalse(d.allowed)
        self.assertEqual(rec.status, BLOCKED)

    def test_unapproved_template_block(self):
        s = svc()
        d = s.register_template("kgf_naya", "KGF", "marketing",
                                "Namaste {name}, nayi jaankari hai.")
        self.assertTrue(d.allowed, d.reasons)
        s.set_consent("cust-in-1", "KGF", True)
        d, rec = s.queue_message(
            "cust-in-1", "KGF", "kgf_naya", {"name": "Asha"},
            country="IN", country_source="server_record", now=T0)
        self.assertFalse(d.allowed)
        self.assertEqual(rec.status, BLOCKED)

    def test_guaranteed_profit_template_register_block(self):
        s = svc()
        d = s.register_template(
            "kgf_vaada", "KGF", "marketing",
            "Namaste {name}, guaranteed profit milega!", approved=True)
        self.assertFalse(d.allowed)
        self.assertIsNone(s.template("kgf_vaada"))

    def test_buy_sell_tip_template_register_block(self):
        s = svc()
        d = s.register_template(
            "bot_tip", "BOT", "marketing",
            "Buy now, sell tip milegi {name}!", approved=True)
        self.assertFalse(d.allowed)
        self.assertIsNone(s.template("bot_tip"))

    def test_disclaimer_not_guaranteed_allow(self):
        s = svc()
        d = s.register_template(
            "kgf_shiksha", "KGF", "marketing",
            "Namaste {name}, ye shiksha hai, profit ki guarantee "
            "nahi hai.", approved=True)
        self.assertTrue(d.allowed, d.reasons)

    def test_param_mein_vaada_block(self):
        s = svc()
        d, rec = s.queue_message(
            "cust-in-1", "KGF", "kgf_support_update",
            {"name": "Asha", "ticket_id": "T1",
             "update": "guaranteed profit pakka"},
            country="IN", country_source="server_record", now=T0)
        self.assertFalse(d.allowed)
        self.assertEqual(rec.status, BLOCKED)

    def test_missing_param_block(self):
        s = svc()
        d, rec = s.queue_message(
            "cust-in-1", "KGF", "kgf_order_confirmed", {"name": "Asha"},
            country="IN", country_source="server_record", now=T0)
        self.assertFalse(d.allowed)
        self.assertEqual(rec.status, BLOCKED)


class TestConsentCountry(unittest.TestCase):
    def test_marketing_bina_consent_block(self):
        s = svc()
        d, rec = kgf_marketing(s)
        self.assertFalse(d.allowed)
        self.assertEqual(rec.status, BLOCKED)

    def test_marketing_consent_ke_baad_allow(self):
        s = svc()
        s.set_consent("cust-in-1", "KGF", True)
        d, rec = kgf_marketing(s)
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(rec.status, QUEUED)

    def test_consent_project_alag(self):
        s = svc()
        s.set_consent("cust-1", "KGF", True)
        d, rec = s.queue_message(
            "cust-1", "BOT", "bot_offer_update", {"name": "Asha"},
            country="KE", country_source="kyc_record", now=T0)
        self.assertFalse(d.allowed)
        self.assertEqual(rec.status, BLOCKED)

    def test_transactional_bina_marketing_consent_allow(self):
        s = svc()
        d, rec = s.queue_message(
            "cust-in-1", "HUB", "hub_payment_received",
            {"name": "Asha", "order_id": "ORD-H1"},
            country="IN", country_source="server_record", now=T0)
        self.assertTrue(d.allowed, d.reasons)

    def test_bot_india_marketing_consent_par_bhi_block(self):
        s = svc()
        s.set_consent("cust-in-1", "BOT", True)
        d, rec = s.queue_message(
            "cust-in-1", "BOT", "bot_offer_update", {"name": "Asha"},
            country="IN", country_source="server_record", now=T0)
        self.assertFalse(d.allowed)
        self.assertEqual(rec.status, BLOCKED)

    def test_bot_ke_default_gate_block_mock_gate_allow(self):
        s = NotificationService()  # asal gate: permitted list khali
        s.set_consent("cust-ke-1", "BOT", True)
        d, _ = s.queue_message(
            "cust-ke-1", "BOT", "bot_offer_update", {"name": "Asha"},
            country="KE", country_source="kyc_record", now=T0)
        self.assertFalse(d.allowed)
        s2 = svc()  # mock KE gate, sirf test
        s2.set_consent("cust-ke-1", "BOT", True)
        d, rec = s2.queue_message(
            "cust-ke-1", "BOT", "bot_offer_update", {"name": "Asha"},
            country="KE", country_source="kyc_record", now=T0)
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(rec.status, QUEUED)

    def test_opt_out_queued_marketing_turant_band(self):
        s = svc()
        s.set_consent("cust-in-1", "KGF", True)
        _, rec = kgf_marketing(s)
        self.assertEqual(rec.status, QUEUED)
        s.opt_out("cust-in-1", "KGF", now=T0)
        self.assertEqual(rec.status, BLOCKED)
        self.assertEqual(s.dispatch_due(now=T0 + DAY), [])


class TestSpamFollowup(unittest.TestCase):
    def test_marketing_daily_limit_2(self):
        s = svc()
        s.set_consent("cust-in-1", "KGF", True)
        self.assertTrue(kgf_marketing(s)[0].allowed)
        self.assertTrue(kgf_marketing(s)[0].allowed)
        d, rec = kgf_marketing(s)
        self.assertFalse(d.allowed)
        self.assertEqual(rec.status, BLOCKED)
        # Agle din phir khula hai.
        d, _ = kgf_marketing(s, now=T0 + DAY)
        self.assertTrue(d.allowed, d.reasons)

    def test_transactional_daily_limit_10(self):
        s = svc()
        for i in range(10):
            d, _ = s.queue_message(
                "cust-in-1", "KGF", "kgf_support_update",
                {"name": "Asha", "ticket_id": f"T{i}", "update": "theek"},
                country="IN", country_source="server_record", now=T0)
            self.assertTrue(d.allowed, d.reasons)
        d, rec = s.queue_message(
            "cust-in-1", "KGF", "kgf_support_update",
            {"name": "Asha", "ticket_id": "T10", "update": "theek"},
            country="IN", country_source="server_record", now=T0)
        self.assertFalse(d.allowed)
        self.assertEqual(rec.status, BLOCKED)

    def _followups(self, s, customer="cust-in-1"):
        s.set_consent(customer, "KGF", True)
        return s.schedule_followups(
            customer, "KGF", "ENQ-1", {"name": "Asha"},
            country="IN", country_source="server_record", now=T0)

    def test_followup_seemit_3_offsets(self):
        s = svc()
        d, made = self._followups(s)
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(len(made), 3)
        self.assertEqual([r.followup_step for r in made], [1, 2, 3])
        self.assertEqual([r.scheduled_at - T0 for r in made],
                         [DAY, 3 * DAY, 7 * DAY])

    def test_followup_idempotent(self):
        s = svc()
        self._followups(s)
        d, made = self._followups(s)
        self.assertTrue(d.allowed)
        self.assertEqual(len(made), 3)
        self.assertEqual(len(s.records(status=QUEUED)), 3)

    def test_followup_bina_consent_block(self):
        s = svc()
        d, made = s.schedule_followups(
            "cust-in-1", "KGF", "ENQ-1", {"name": "Asha"},
            country="IN", country_source="server_record", now=T0)
        self.assertFalse(d.allowed)
        self.assertEqual(made[0].status, BLOCKED)

    def test_opt_out_followup_turant_band(self):
        s = svc()
        _, made = self._followups(s)
        s.opt_out("cust-in-1", "KGF", now=T0)
        self.assertTrue(all(r.status == BLOCKED for r in made))
        self.assertEqual(s.dispatch_due(now=T0 + 30 * DAY), [])

    def test_stop_followups(self):
        s = svc()
        _, made = self._followups(s)
        s.stop_followups("cust-in-1", "KGF", reason="jawab mil gaya")
        self.assertTrue(all(r.status == BLOCKED for r in made))

    def test_dispatch_due_sent_future_queued(self):
        s = svc()
        _, made = self._followups(s)
        done = s.dispatch_due(now=T0 + DAY)
        self.assertEqual([r.message_id for r in done],
                         [made[0].message_id])
        self.assertEqual(made[0].status, SENT)
        self.assertEqual(made[1].status, QUEUED)

    def test_dispatch_fail_mark(self):
        s = svc()
        _, rec = s.queue_message(
            "cust-in-1", "KGF", "kgf_order_confirmed",
            {"name": "Asha", "order_id": "ORD-K1"},
            country="IN", country_source="server_record", now=T0)
        s.dispatch_due(now=T0, fail_message_ids={rec.message_id})
        self.assertEqual(rec.status, FAILED)

    def test_record_fields(self):
        s = svc()
        kgf_marketing(s)  # blocked, phir bhi record
        row = s.records(project="KGF", customer_id="cust-in-1")[0]
        for key in ("project", "customer_id", "template_id",
                    "created_at", "scheduled_at", "status", "reason"):
            self.assertIn(key, row)
        self.assertEqual(row["status"], BLOCKED)


def bot_engine(amount=72, item_id="bot-1m"):
    eng = OrderEngine(ledger=PaymentLedger(country_gate=KE_GATE))
    d, order = eng.create_order(
        "ORD-B1", "BOT", amount, "USD", customer_id="cust-ke-1",
        country="KE", country_source="kyc_record", item_id=item_id,
        now=T0)
    assert d.allowed, d.reasons
    return eng, order


def pay_and_confirm(eng, order, days=30):
    eng.begin_payment(order.order_id, now=T0)
    payload = {"event": "payment.captured", "order_id": order.order_id,
               "payment_id": "pay_1", "amount": float(order.amount),
               "currency": order.currency, "project": order.project,
               "customer_id": order.customer_id, "country": order.country,
               "country_source": order.country_source}
    raw = json.dumps(payload).encode()
    sig = hmac.new(SECRET.encode(), raw, hashlib.sha256).hexdigest()
    d, _ = eng.ledger.handle_webhook(raw, sig, SECRET, now=T0)
    assert d.allowed, d.reasons
    d, order = eng.confirm_order(order.order_id, "pay_1",
                                 entitlement_days=days, now=T0)
    assert d.allowed, d.reasons
    return order


class TestEntitlementBridge(unittest.TestCase):
    def _bridge(self, eng):
        subs = SubscriptionService(country_gate=KE_GATE)
        return EntitlementBridge(eng, subs), subs

    def test_confirmed_order_se_plan_khula(self):
        eng, order = bot_engine()
        pay_and_confirm(eng, order)
        bridge, subs = self._bridge(eng)
        d = bridge.activate_from_order("ORD-B1", now=T0)
        self.assertTrue(d.allowed, d.reasons)
        status = subs.status("cust-ke-1", now=T0)
        self.assertTrue(status["active"])
        self.assertEqual(status["plan"], "bot_1m")
        self.assertEqual(status["live_status"], "DISABLED")

    def test_unconfirmed_order_se_plan_band(self):
        eng, order = bot_engine()
        bridge, subs = self._bridge(eng)
        d = bridge.activate_from_order("ORD-B1", now=T0)
        self.assertFalse(d.allowed)
        eng.begin_payment("ORD-B1", now=T0)
        d = bridge.activate_from_order("ORD-B1", now=T0)
        self.assertFalse(d.allowed)
        self.assertEqual(subs.status("cust-ke-1", now=T0)["status"],
                         "none")

    def test_kgf_order_se_bot_plan_band(self):
        eng = OrderEngine(ledger=PaymentLedger(country_gate=KE_GATE))
        d, _ = eng.create_order(
            "ORD-K1", "KGF", 99, "INR", customer_id="cust-in-1",
            country="IN", country_source="server_record",
            item_id="entry-99", now=T0)
        self.assertTrue(d.allowed, d.reasons)
        bridge, _ = self._bridge(eng)
        self.assertFalse(bridge.activate_from_order("ORD-K1", now=T0)
                         .allowed)

    def test_activate_idempotent(self):
        eng, order = bot_engine()
        pay_and_confirm(eng, order)
        bridge, subs = self._bridge(eng)
        self.assertTrue(bridge.activate_from_order("ORD-B1", now=T0)
                        .allowed)
        d = bridge.activate_from_order("ORD-B1", now=T0 + DAY)
        self.assertTrue(d.allowed, d.reasons)
        self.assertTrue(subs.status("cust-ke-1", now=T0 + DAY)["active"])

    def test_amount_mismatch_plan_band(self):
        eng, order = bot_engine(amount=70)
        pay_and_confirm(eng, order)
        bridge, subs = self._bridge(eng)
        d = bridge.activate_from_order("ORD-B1", now=T0)
        self.assertFalse(d.allowed)
        self.assertEqual(subs.status("cust-ke-1", now=T0)["status"],
                         "none")

    def test_expiry_par_sync_band(self):
        eng, order = bot_engine()
        pay_and_confirm(eng, order, days=30)
        bridge, subs = self._bridge(eng)
        bridge.activate_from_order("ORD-B1", now=T0)
        d = bridge.sync_from_order("ORD-B1", now=T0 + 31 * DAY)
        self.assertTrue(d.allowed, d.reasons)
        status = subs.status("cust-ke-1", now=T0 + 31 * DAY)
        self.assertFalse(status["active"])
        self.assertEqual(status["status"], "expired")
        gate = subs.auto_gate("cust-ke-1", "demo", now=T0 + 31 * DAY)
        self.assertEqual(gate.status, BLOCK)

    def test_refund_par_sync_radd(self):
        eng, order = bot_engine()
        pay_and_confirm(eng, order)
        bridge, subs = self._bridge(eng)
        bridge.activate_from_order("ORD-B1", now=T0)
        eng.request_refund("ORD-B1", now=T0 + DAY)
        d = bridge.sync_from_order("ORD-B1", now=T0 + DAY)
        self.assertTrue(d.allowed, d.reasons)
        status = subs.status("cust-ke-1", now=T0 + DAY)
        self.assertFalse(status["active"])
        self.assertEqual(status["status"], "refunded")


if __name__ == "__main__":
    unittest.main()

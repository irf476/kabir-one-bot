"""Customer Support + Complaint + Refund Dispute test (Step 105).

Sab MOCK/in-memory hai: asal refund nahi, asal message nahi,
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
from integrations.core import ALLOW, BLOCK  # noqa: E402
from integrations.country_access import CountryAccessGate  # noqa: E402
from integrations.notifications import NotificationService  # noqa: E402
from integrations.payment_ledger import PaymentLedger, VERIFIED  # noqa: E402
from integrations.support import (  # noqa: E402
    ACKNOWLEDGED, ACTION_REQUIRED, ASSIGNED, CLOSED, INVESTIGATING,
    REFUND_APPROVED, REFUND_REJECTED, REFUND_REQUESTED, REOPENED,
    RESOLVED, TICKET_CREATED, SupportService)

SECRET = "test-secret-demo-only"
KE_GATE = CountryAccessGate(permitted_bot_countries={"KE"})
T0 = 1_700_000_000.0


def signed(payload):
    raw = json.dumps(payload).encode()
    sig = hmac.new(SECRET.encode(), raw, hashlib.sha256).hexdigest()
    return raw, sig


def verified_payment(ledger, project="KGF", amount=99, currency="INR",
                     order_id="O-K1", payment_id="pay_k1",
                     customer_id="cust-1", country="IN"):
    d = ledger.register_order(order_id, project, amount, currency,
                              customer_id=customer_id, country=country,
                              country_source="server_record")
    assert d.allowed, d.reasons
    raw, sig = signed({
        "event": "payment.captured", "order_id": order_id,
        "payment_id": payment_id, "amount": amount, "currency": currency,
        "project": project, "customer_id": customer_id,
        "country": country, "country_source": "server_record"})
    d, entry = ledger.handle_webhook(raw, sig, SECRET)
    assert d.allowed and entry.status == VERIFIED, d.reasons
    return entry


def make_service():
    ledger = PaymentLedger(country_gate=KE_GATE)
    return SupportService(ledger=ledger,
                          notifications=NotificationService()), ledger


def kgf_ticket(svc, **over):
    kw = dict(customer_name="Test Grahak", category="payment",
              order_id="O-K1", payment_id="pay_k1", now=T0)
    kw.update(over)
    d, ticket = svc.create_ticket("KGF", "cust-1", "Payment kata, access nahi",
                                  **kw)
    assert d.allowed, d.reasons
    return ticket


class TestTicketCreate(unittest.TestCase):
    def setUp(self):
        self.svc, self.ledger = make_service()
        verified_payment(self.ledger)

    def test_ticket_bana_unique_id_sla_target(self):
        t = kgf_ticket(self.svc)
        self.assertEqual(t.state, TICKET_CREATED)
        self.assertTrue(t.ticket_id.startswith("SUP-KGF-"))
        self.assertEqual(t.order_id, "O-K1")
        self.assertEqual(t.first_response_target, T0 + 4 * 3600)
        self.assertEqual(t.resolution_target, T0 + 72 * 3600)
        t2 = kgf_ticket(self.svc)
        self.assertNotEqual(t.ticket_id, t2.ticket_id)

    def test_teen_project_alag(self):
        kgf_ticket(self.svc)
        d, hub = self.svc.create_ticket("HUB", "cust-2", "Vendor nahi aaya",
                                        now=T0)
        self.assertTrue(d.allowed)
        d, bot = self.svc.create_ticket("BOT", "cust-3", "Install dikkat",
                                        now=T0)
        self.assertTrue(d.allowed)
        self.assertEqual(len(self.svc.tickets(project="KGF")), 1)
        self.assertEqual(len(self.svc.tickets(project="HUB")), 1)
        self.assertEqual(len(self.svc.tickets(project="BOT")), 1)
        summary = self.svc.summary()
        self.assertEqual(summary["KGF"]["tickets"], 1)
        self.assertEqual(summary["HUB"]["tickets"], 1)

    def test_galat_project_customer_subject_category_block(self):
        for args, kw in [
                (("XYZ", "c1", "s"), {}),
                (("KGF", "", "s"), {}),
                (("KGF", "c1", "  "), {}),
                (("KGF", "c1", "s"), {"category": "bogus"})]:
            d, t = self.svc.create_ticket(*args, now=T0, **kw)
            self.assertEqual(d.status, BLOCK)
            self.assertIsNone(t)

    def test_payment_jod_unknown_block(self):
        d, t = self.svc.create_ticket("KGF", "cust-1", "s",
                                      payment_id="pay_nahi", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(t)

    def test_payment_jod_doosra_project_block(self):
        d, t = self.svc.create_ticket("HUB", "cust-1", "s",
                                      payment_id="pay_k1", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(t)

    def test_payment_jod_doosra_customer_block(self):
        d, t = self.svc.create_ticket("KGF", "cust-9", "s",
                                      payment_id="pay_k1", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_payment_jod_order_mismatch_block(self):
        d, t = self.svc.create_ticket("KGF", "cust-1", "s", order_id="O-X",
                                      payment_id="pay_k1", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_bina_payment_ticket_banta_hai(self):
        d, t = self.svc.create_ticket("HUB", "cust-2", "Jaankari chahiye",
                                      now=T0)
        self.assertTrue(d.allowed)
        self.assertEqual(t.payment_id, "")


class TestStateMachine(unittest.TestCase):
    def setUp(self):
        self.svc, self.ledger = make_service()
        verified_payment(self.ledger)
        self.t = kgf_ticket(self.svc)

    def go(self, state, role="SUPPORT", actor_id="staff-1", now=T0 + 60):
        return self.svc.transition(self.t.ticket_id, state,
                                   actor_role=role, actor_id=actor_id,
                                   now=now)

    def test_poora_sahi_raasta(self):
        for state in (ACKNOWLEDGED, ASSIGNED, INVESTIGATING,
                      ACTION_REQUIRED, INVESTIGATING, RESOLVED, CLOSED):
            d = self.go(state)
            self.assertTrue(d.allowed, (state, d.reasons))
            self.assertEqual(self.t.state, state)
        self.assertGreater(self.t.first_response_at, 0)
        self.assertGreater(self.t.resolved_at, 0)

    def test_galat_badlav_block_state_nahi_badli(self):
        for state in (INVESTIGATING, ACTION_REQUIRED, RESOLVED, CLOSED,
                      REOPENED, TICKET_CREATED):
            d = self.go(state)
            self.assertEqual(d.status, BLOCK, state)
            self.assertEqual(self.t.state, TICKET_CREATED)

    def test_closed_se_seedha_investigating_block_reopen_allow(self):
        for state in (ACKNOWLEDGED, ASSIGNED, INVESTIGATING, RESOLVED,
                      CLOSED):
            self.assertTrue(self.go(state).allowed)
        self.assertEqual(self.go(INVESTIGATING).status, BLOCK)
        self.assertTrue(self.go(REOPENED).allowed)
        self.assertEqual(self.t.reopened_count, 1)
        self.assertTrue(self.go(INVESTIGATING).allowed)

    def test_unknown_state_aur_ticket_block(self):
        self.assertEqual(self.go("BOGUS").status, BLOCK)
        d = self.svc.transition("SUP-KGF-999999", ACKNOWLEDGED,
                                actor_role="SUPPORT", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_developer_auditor_customer_staff_kaam_block(self):
        for role in ("DEVELOPER", "AUDITOR", "CUSTOMER", "BOGUS", ""):
            d = self.go(ACKNOWLEDGED, role=role, actor_id="cust-1")
            self.assertEqual(d.status, BLOCK, role)
        self.assertEqual(self.t.state, TICKET_CREATED)

    def test_owner_admin_support_allow(self):
        self.assertTrue(self.go(ACKNOWLEDGED, role="OWNER").allowed)
        self.assertTrue(self.go(ASSIGNED, role="ADMIN").allowed)
        self.assertTrue(self.go(INVESTIGATING, role="SUPPORT").allowed)

    def test_customer_apna_reopen_doosra_block(self):
        for state in (ACKNOWLEDGED, ASSIGNED, INVESTIGATING, RESOLVED):
            self.assertTrue(self.go(state).allowed)
        d = self.go(REOPENED, role="CUSTOMER", actor_id="cust-9")
        self.assertEqual(d.status, BLOCK)
        d = self.go(REOPENED, role="CUSTOMER", actor_id="cust-1")
        self.assertTrue(d.allowed)
        self.assertEqual(self.t.state, REOPENED)

    def test_assign_state_aur_role(self):
        d = self.svc.assign(self.t.ticket_id, "staff-7",
                            actor_role="DEVELOPER", now=T0)
        self.assertEqual(d.status, BLOCK)
        d = self.svc.assign(self.t.ticket_id, "staff-7",
                            actor_role="SUPPORT", now=T0)
        self.assertTrue(d.allowed)
        self.assertEqual(self.t.state, ASSIGNED)
        self.assertEqual(self.t.assignee_id, "staff-7")
        # Aage badhe ticket par reassign, state wahi.
        self.assertTrue(self.go(INVESTIGATING).allowed)
        d = self.svc.assign(self.t.ticket_id, "staff-8",
                            actor_role="ADMIN", now=T0)
        self.assertTrue(d.allowed)
        self.assertEqual(self.t.state, INVESTIGATING)
        self.assertEqual(self.t.assignee_id, "staff-8")

    def test_resolved_assign_block(self):
        for state in (ACKNOWLEDGED, ASSIGNED, INVESTIGATING, RESOLVED):
            self.assertTrue(self.go(state).allowed)
        d = self.svc.assign(self.t.ticket_id, "staff-7",
                            actor_role="SUPPORT", now=T0)
        self.assertEqual(d.status, BLOCK)


class TestReplyTemplate(unittest.TestCase):
    def setUp(self):
        self.svc, self.ledger = make_service()
        verified_payment(self.ledger)
        self.t = kgf_ticket(self.svc)

    def test_jawab_approved_template_queue(self):
        d, rec = self.svc.reply(self.t.ticket_id,
                                "Aapki shikayat mil gayi, jaanch chal rahi hai",
                                actor_role="SUPPORT", now=T0 + 120)
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(rec.template_id, "kgf_support_update")
        self.assertEqual(rec.project, "KGF")
        self.assertIn(self.t.ticket_id, rec.rendered)
        self.assertEqual(self.t.first_response_at, T0 + 120)

    def test_vaada_wala_jawab_block(self):
        for text in ("Aapko guaranteed profit milega",
                     "Pakka profit hoga, buy now"):
            d, rec = self.svc.reply(self.t.ticket_id, text,
                                    actor_role="SUPPORT", now=T0)
            self.assertEqual(d.status, BLOCK, text)
            self.assertIsNone(rec)
        self.assertEqual(self.t.first_response_at, 0)

    def test_disclaimer_wala_jawab_allow(self):
        d, rec = self.svc.reply(
            self.t.ticket_id,
            "Dhyaan dein, profit ki guarantee nahi hoti, ye shiksha hai",
            actor_role="SUPPORT", now=T0)
        self.assertTrue(d.allowed, d.reasons)

    def test_developer_jawab_block(self):
        d, rec = self.svc.reply(self.t.ticket_id, "Update hai",
                                actor_role="DEVELOPER", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_closed_ticket_jawab_block(self):
        for state in (ACKNOWLEDGED, ASSIGNED, INVESTIGATING, RESOLVED,
                      CLOSED):
            self.svc.transition(self.t.ticket_id, state,
                                actor_role="SUPPORT", now=T0)
        d, rec = self.svc.reply(self.t.ticket_id, "Update hai",
                                actor_role="SUPPORT", now=T0)
        self.assertEqual(d.status, BLOCK)


class TestRefund(unittest.TestCase):
    def setUp(self):
        self.svc, self.ledger = make_service()
        verified_payment(self.ledger)  # KGF 99 INR VERIFIED
        self.t = kgf_ticket(self.svc)

    def request(self, amount=99, role="SUPPORT", **kw):
        return self.svc.request_refund(self.t.ticket_id, amount,
                                       actor_role=role, now=T0 + 300, **kw)

    def test_refund_maang_aur_admin_approve_ledger_record(self):
        d, refund = self.request()
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(refund.status, REFUND_REQUESTED)
        d, refund = self.svc.approve_refund(refund.refund_id,
                                            actor_role="ADMIN", now=T0 + 400)
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(refund.status, REFUND_APPROVED)
        self.assertEqual(refund.decided_by_role, "ADMIN")
        entry = self.ledger.entry("pay_k1")
        self.assertEqual(float(entry.refunded_amount), 99.0)
        self.assertTrue(refund.ledger_refund_id)
        self.assertIsNotNone(self.ledger.entry(refund.ledger_refund_id))

    def test_owner_approve_allow(self):
        d, refund = self.request(amount=50)
        self.assertTrue(d.allowed)
        d, refund = self.svc.approve_refund(refund.refund_id,
                                            actor_role="OWNER", now=T0)
        self.assertTrue(d.allowed)

    def test_support_approve_block_refund_pending_raha(self):
        d, refund = self.request()
        self.assertTrue(d.allowed)
        for role in ("SUPPORT", "DEVELOPER", "AUDITOR", "CUSTOMER"):
            d, r = self.svc.approve_refund(refund.refund_id,
                                           actor_role=role, now=T0)
            self.assertEqual(d.status, BLOCK, role)
            self.assertEqual(r.status, REFUND_REQUESTED)
        self.assertEqual(float(self.ledger.entry("pay_k1").refunded_amount),
                         0.0)

    def test_support_reject_block_admin_reject_allow(self):
        d, refund = self.request()
        d, r = self.svc.reject_refund(refund.refund_id,
                                      actor_role="SUPPORT", now=T0)
        self.assertEqual(d.status, BLOCK)
        d, r = self.svc.reject_refund(refund.refund_id,
                                      actor_role="ADMIN", now=T0)
        self.assertTrue(d.allowed)
        self.assertEqual(r.status, REFUND_REJECTED)
        # Reject ke baad approve band.
        d, r = self.svc.approve_refund(refund.refund_id,
                                       actor_role="ADMIN", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_rakam_asal_payment_se_zyada_block(self):
        d, refund = self.request(amount=100)
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(refund)
        d, refund = self.request(amount=0)
        self.assertEqual(d.status, BLOCK)
        d, refund = self.request(amount="galat")
        self.assertEqual(d.status, BLOCK)

    def test_partial_refund_ke_baad_bacha_hua_hi_seema(self):
        d, refund = self.request(amount=60)
        self.svc.approve_refund(refund.refund_id, actor_role="ADMIN",
                                now=T0)
        d, refund2 = self.request(amount=40)
        self.assertEqual(d.status, BLOCK)  # bacha sirf 39
        d, refund2 = self.request(amount=39)
        self.assertTrue(d.allowed, d.reasons)
        d, refund2 = self.svc.approve_refund(refund2.refund_id,
                                             actor_role="ADMIN", now=T0)
        self.assertTrue(d.allowed)
        # Poora refund ho gaya, ab aur nahi.
        d, refund3 = self.request(amount=1)
        self.assertEqual(d.status, BLOCK)

    def test_duplicate_pending_refund_block(self):
        d, refund = self.request(amount=10)
        self.assertTrue(d.allowed)
        d, dup = self.request(amount=10)
        self.assertEqual(d.status, BLOCK)
        self.assertEqual(dup.refund_id, refund.refund_id)

    def test_duplicate_refund_id_block(self):
        d, refund = self.request(amount=10, refund_id="REF-MERA-1")
        self.assertTrue(d.allowed)
        self.svc.reject_refund("REF-MERA-1", actor_role="ADMIN", now=T0)
        d, dup = self.request(amount=10, refund_id="REF-MERA-1")
        self.assertEqual(d.status, BLOCK)

    def test_bina_payment_jod_refund_block(self):
        d, t = self.svc.create_ticket("HUB", "cust-2", "Shikayat", now=T0)
        d, refund = self.svc.request_refund(t.ticket_id, 100,
                                            actor_role="SUPPORT", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(refund)

    def test_pending_payment_par_refund_block(self):
        self.ledger.register_order("O-K2", "KGF", 99, "INR",
                                   customer_id="cust-1", country="IN",
                                   country_source="server_record")
        d, entry = self.ledger.record_payment(
            "O-K2", "pay_pending", 99, "INR", project="KGF",
            customer_id="cust-1", country="IN",
            country_source="server_record")
        d, t = self.svc.create_ticket("KGF", "cust-1", "Refund chahiye",
                                      payment_id="pay_pending", now=T0)
        self.assertTrue(d.allowed)
        d, refund = self.svc.request_refund(t.ticket_id, 99,
                                            actor_role="SUPPORT", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(refund)

    def test_developer_refund_maang_block(self):
        d, refund = self.request(role="DEVELOPER")
        self.assertEqual(d.status, BLOCK)

    def test_dobara_approve_block(self):
        d, refund = self.request(amount=10)
        self.svc.approve_refund(refund.refund_id, actor_role="ADMIN",
                                now=T0)
        d, r = self.svc.approve_refund(refund.refund_id,
                                       actor_role="ADMIN", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertEqual(float(self.ledger.entry("pay_k1").refunded_amount),
                         10.0)


class TestSlaAudit(unittest.TestCase):
    def setUp(self):
        self.svc, self.ledger = make_service()
        verified_payment(self.ledger)
        self.t = kgf_ticket(self.svc)

    def test_der_par_alert_ek_baar(self):
        alerts = self.svc.check_sla(now=T0 + 5 * 3600)
        self.assertEqual(len(alerts), 1)
        self.assertEqual(alerts[0]["kind"], "first_response")
        # Dobara check par wahi alert phir nahi.
        self.assertEqual(self.svc.check_sla(now=T0 + 6 * 3600), [])
        alerts = self.svc.check_sla(now=T0 + 73 * 3600)
        self.assertEqual(len(alerts), 1)
        self.assertEqual(alerts[0]["kind"], "resolution")
        self.assertEqual(len(self.svc.alerts(project="KGF")), 2)
        self.assertEqual(len(self.svc.alerts(project="HUB")), 0)

    def test_samay_par_jawab_aur_hal_alert_nahi(self):
        self.svc.reply(self.t.ticket_id, "Jaanch chal rahi hai",
                       actor_role="SUPPORT", now=T0 + 3600)
        for state in (ACKNOWLEDGED, ASSIGNED, INVESTIGATING, RESOLVED):
            self.svc.transition(self.t.ticket_id, state,
                                actor_role="SUPPORT", now=T0 + 2 * 3600)
        self.assertEqual(self.svc.check_sla(now=T0 + 100 * 3600), [])

    def test_audit_har_badlav_secret_text_bina(self):
        d, t = self.svc.create_ticket(
            "HUB", "cust-2", "Shikayat",
            description="mera khufiya text aur password jaisa shabd",
            now=T0)
        self.svc.transition(t.ticket_id, ACKNOWLEDGED,
                            actor_role="SUPPORT", now=T0)
        self.svc.reply(t.ticket_id, "Jaanch chal rahi hai",
                       actor_role="SUPPORT", now=T0)
        audit = self.svc.audit_log()
        self.assertTrue(audit)
        blob = json.dumps(audit)
        self.assertNotIn("khufiya", blob)
        self.assertNotIn("Jaanch chal", blob)
        self.assertNotIn(SECRET, blob)
        events = [row["event"] for row in audit]
        self.assertIn("ticket_created", events)
        self.assertIn("ticket_transition", events)
        self.assertIn("ticket_reply_queued", events)


if __name__ == "__main__":
    unittest.main()

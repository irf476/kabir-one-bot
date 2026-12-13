"""Lead funnel backend khaaka test (terahva module).

Sab MOCK/in-memory hai: asal lead nahi, network nahi, message
nahi jaata, payment nahi. Mock permitted KE sirf test ke liye
hai; asal permitted list aaj khali hai, BOT+India lead hamesha
BLOCK. PAID sirf sahi signature wale mock webhook se bane
ledger VERIFIED entry se hota hai.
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
from integrations.leads import (  # noqa: E402
    CONTACTED, DEMO, LOST, NEW, PAID, QUALIFIED, LeadService,
    mask_contact, normalize_contact)
from integrations.notifications import BLOCKED, QUEUED  # noqa: E402
from integrations.order_engine import OrderEngine  # noqa: E402

SECRET = "test-secret-demo-only"
KE_GATE = CountryAccessGate(permitted_bot_countries={"KE"})
T0 = 1_700_000_000.0
DAY = 86400.0


def svc(gate=None, order_engine=None):
    return LeadService(country_gate=gate or KE_GATE,
                       order_engine=order_engine)


def kgf_lead(service, contact="asha@example.com", interest="entry_pack",
             now=T0, **kw):
    kw.setdefault("country", "IN")
    kw.setdefault("country_source", "server_record")
    return service.create_lead("KGF", "Asha Verma", contact,
                               interest=interest, now=now, **kw)


def bot_lead(service, contact="kamau@example.co.ke", now=T0, **kw):
    kw.setdefault("country", "KE")
    kw.setdefault("country_source", "kyc_record")
    return service.create_lead("BOT", "Kamau Njoroge", contact,
                               interest="bot_trial", now=now, **kw)


def pay_verified(ledger, order_id, payment_id, amount, currency, project,
                 customer_id, country, country_source, now=T0):
    payload = {"event": "payment.captured", "order_id": order_id,
               "payment_id": payment_id, "amount": amount,
               "currency": currency, "project": project,
               "customer_id": customer_id, "country": country,
               "country_source": country_source}
    raw = json.dumps(payload).encode()
    sig = hmac.new(SECRET.encode(), raw, hashlib.sha256).hexdigest()
    return ledger.handle_webhook(raw, sig, SECRET, now=now)


class TestCreateAndCountryGate(unittest.TestCase):
    def test_kgf_india_lead_new_utm_record(self):
        s = svc()
        d, lead = kgf_lead(s, utm_source="YouTube", utm_medium="shorts",
                           utm_campaign="dec13")
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(lead.status, NEW)
        self.assertEqual(lead.utm_source, "youtube")
        self.assertEqual(lead.country, "IN")
        self.assertFalse(lead.marketing_consent)

    def test_bot_india_lead_block(self):
        s = svc()
        d, lead = s.create_lead("BOT", "Asha", "asha@example.com",
                                country="IN",
                                country_source="server_record", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(lead)
        self.assertEqual(s.report()["BOT"]["enquiry"], 0)

    def test_bot_unknown_country_block(self):
        s = svc()
        d, lead = s.create_lead("BOT", "Kamau", "k@example.co.ke",
                                country="ZZ",
                                country_source="kyc_record", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(lead)

    def test_client_claim_block(self):
        s = svc()
        d, lead = kgf_lead(s, country_source="client_claim")
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(lead)

    def test_default_gate_bot_ke_bhi_block(self):
        # Asal haalat: permitted list khali, Bot kahin ALLOW nahi.
        s = LeadService()
        d, lead = bot_lead(s)
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(lead)

    def test_bot_ke_mock_permitted_allow(self):
        s = svc()
        d, lead = bot_lead(s)
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(lead.project, "BOT")

    def test_kgf_worldwide_review_wait_lead_nahi_banta(self):
        s = svc()
        d, lead = s.create_lead("KGF", "John", "john@example.com",
                                country="US",
                                country_source="server_record", now=T0)
        self.assertEqual(d.status, WAIT)
        self.assertIsNone(lead)

    def test_hub_india_allow_project_alag(self):
        s = svc()
        d, lead = s.create_lead("HUB", "Ravi", "ravi@example.com",
                                country="IN",
                                country_source="server_record",
                                interest="dukaan_setup", now=T0)
        self.assertTrue(d.allowed, d.reasons)
        report = s.report()
        self.assertEqual(report["HUB"]["enquiry"], 1)
        self.assertEqual(report["KGF"]["enquiry"], 0)
        self.assertEqual(report["BOT"]["enquiry"], 0)

    def test_galat_contact_naam_utm_block(self):
        s = svc()
        d, _ = kgf_lead(s, contact="asha-at-example")
        self.assertEqual(d.status, BLOCK)
        d, _ = s.create_lead("KGF", "  ", "asha@example.com",
                             country="IN",
                             country_source="server_record", now=T0)
        self.assertEqual(d.status, BLOCK)
        d, _ = kgf_lead(s, utm_source="youtube shorts!")
        self.assertEqual(d.status, BLOCK)

    def test_vaada_shabd_interest_block(self):
        s = svc()
        d, lead = kgf_lead(s, interest="guaranteed profit chahiye")
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(lead)


class TestDuplicateSpamHoneypot(unittest.TestCase):
    def test_duplicate_enquiry_purani_lead_jawab(self):
        s = svc()
        _, first = kgf_lead(s)
        d, second = kgf_lead(s, contact="ASHA@example.com", now=T0 + 3600)
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(second.lead_id, first.lead_id)
        self.assertEqual(s.report()["KGF"]["enquiry"], 1)

    def test_alag_interest_alag_lead(self):
        s = svc()
        kgf_lead(s)
        d, lead = kgf_lead(s, interest="pay_point", now=T0 + 60)
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(s.report()["KGF"]["enquiry"], 2)

    def test_lost_ke_baad_nayi_enquiry_banti(self):
        s = svc()
        _, first = kgf_lead(s)
        s.transition(first.lead_id, CONTACTED, now=T0)
        s.transition(first.lead_id, LOST, now=T0)
        d, lead = kgf_lead(s, now=T0 + DAY)
        self.assertTrue(d.allowed, d.reasons)
        self.assertNotEqual(lead.lead_id, first.lead_id)

    def test_duplicate_lead_id_idempotent_conflict(self):
        s = svc()
        _, first = kgf_lead(s, lead_id="LEAD-X1")
        d, again = kgf_lead(s, lead_id="LEAD-X1", now=T0 + 60)
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(again.lead_id, first.lead_id)
        d, _ = kgf_lead(s, contact="doosra@example.com",
                        lead_id="LEAD-X1", now=T0 + 120)
        self.assertEqual(d.status, BLOCK)

    def test_spam_seema_ek_din_teen(self):
        s = svc()
        for i in range(3):
            d, _ = kgf_lead(s, interest=f"interest_{i}", now=T0 + i)
            self.assertTrue(d.allowed, d.reasons)
        d, lead = kgf_lead(s, interest="interest_4", now=T0 + 10)
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(lead)
        # Agle din phir khula hai.
        d, _ = kgf_lead(s, interest="interest_5", now=T0 + DAY + 10)
        self.assertTrue(d.allowed, d.reasons)

    def test_honeypot_bhara_block_lead_nahi(self):
        s = svc()
        d, lead = kgf_lead(s, honeypot="http://spam.example")
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(lead)
        self.assertEqual(s.report()["KGF"]["enquiry"], 0)

    def test_form_bahut_jaldi_spam_block(self):
        s = svc()
        d, lead = kgf_lead(s, form_opened_at=T0 - 1, now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(lead)
        d, lead = kgf_lead(s, form_opened_at=T0 - 30, now=T0)
        self.assertTrue(d.allowed, d.reasons)


class TestStatusFlow(unittest.TestCase):
    def test_poora_raasta_new_se_demo(self):
        s = svc()
        _, lead = kgf_lead(s)
        for status in (CONTACTED, QUALIFIED, DEMO):
            d, lead = s.transition(lead.lead_id, status, now=T0)
            self.assertTrue(d.allowed, d.reasons)
        self.assertTrue(lead.reached_demo)
        self.assertEqual(s.report()["KGF"]["demo"], 1)

    def test_galat_badlav_block_sthiti_wahi(self):
        s = svc()
        _, lead = kgf_lead(s)
        d, lead = s.transition(lead.lead_id, DEMO, now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertEqual(lead.status, NEW)

    def test_generic_paid_block(self):
        s = svc()
        _, lead = kgf_lead(s)
        d, lead = s.transition(lead.lead_id, PAID, now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertEqual(lead.status, NEW)
        self.assertEqual(s.report()["KGF"]["paid"], 0)


class TestMarkPaid(unittest.TestCase):
    def _kgf_paid_setup(self, s):
        _, lead = kgf_lead(s)
        s.link_order(lead.lead_id, "ORD-K1", customer_id="cust-in-1",
                     now=T0)
        d = s.ledger.register_order(
            "ORD-K1", "KGF", 99, "INR", customer_id="cust-in-1",
            country="IN", country_source="server_record", now=T0)
        self.assertTrue(d.allowed, d.reasons)
        return lead

    def test_verified_payment_se_paid(self):
        s = svc()
        lead = self._kgf_paid_setup(s)
        d, entry = pay_verified(s.ledger, "ORD-K1", "pay_1", 99, "INR",
                                "KGF", "cust-in-1", "IN", "server_record")
        self.assertTrue(d.allowed, d.reasons)
        d, lead = s.mark_paid(lead.lead_id, "ORD-K1", "pay_1", now=T0)
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(lead.status, PAID)
        self.assertTrue(lead.reached_paid)
        self.assertEqual(s.report()["KGF"]["paid"], 1)

    def test_body_daava_jhootha_paid_block(self):
        s = svc()
        lead = self._kgf_paid_setup(s)
        d, lead = s.mark_paid(lead.lead_id, "ORD-K1", "pay_jhootha",
                              body_verified=True, paid=True, now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertEqual(lead.status, NEW)

    def test_pending_payment_paid_block_wait(self):
        s = svc()
        lead = self._kgf_paid_setup(s)
        s.ledger.record_payment("ORD-K1", "pay_p", 99, "INR",
                                project="KGF", customer_id="cust-in-1",
                                country="IN",
                                country_source="server_record",
                                verified=True, now=T0)
        d, lead = s.mark_paid(lead.lead_id, "ORD-K1", "pay_p", now=T0)
        self.assertEqual(d.status, WAIT)
        self.assertEqual(lead.status, NEW)

    def test_project_mismatch_paid_block(self):
        s = svc()
        lead = self._kgf_paid_setup(s)
        s.ledger.register_order("ORD-H1", "HUB", 4999, "INR",
                                customer_id="cust-in-1", country="IN",
                                country_source="server_record", now=T0)
        pay_verified(s.ledger, "ORD-H1", "pay_h", 4999, "INR", "HUB",
                     "cust-in-1", "IN", "server_record")
        d, lead = s.mark_paid(lead.lead_id, "ORD-H1", "pay_h", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertEqual(lead.status, NEW)

    def test_customer_mismatch_paid_block(self):
        s = svc()
        lead = self._kgf_paid_setup(s)
        pay_verified(s.ledger, "ORD-K1", "pay_1", 99, "INR", "KGF",
                     "cust-doosra", "IN", "server_record")
        d, lead = s.mark_paid(lead.lead_id, "ORD-K1", "pay_1", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertEqual(lead.status, NEW)

    def test_refunded_payment_paid_block(self):
        s = svc()
        lead = self._kgf_paid_setup(s)
        pay_verified(s.ledger, "ORD-K1", "pay_1", 99, "INR", "KGF",
                     "cust-in-1", "IN", "server_record")
        d, _ = s.ledger.record_refund("pay_1", "rf_1", 99, now=T0)
        self.assertTrue(d.allowed, d.reasons)
        d, lead = s.mark_paid(lead.lead_id, "ORD-K1", "pay_1", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertEqual(lead.status, NEW)

    def test_paid_idempotent_alag_payment_conflict(self):
        s = svc()
        lead = self._kgf_paid_setup(s)
        pay_verified(s.ledger, "ORD-K1", "pay_1", 99, "INR", "KGF",
                     "cust-in-1", "IN", "server_record")
        s.mark_paid(lead.lead_id, "ORD-K1", "pay_1", now=T0)
        d, _ = s.mark_paid(lead.lead_id, "ORD-K1", "pay_1", now=T0)
        self.assertTrue(d.allowed, d.reasons)
        d, _ = s.mark_paid(lead.lead_id, "ORD-K1", "pay_2", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_order_engine_confirmed_lazmi(self):
        eng = OrderEngine(country_gate=KE_GATE)
        s = svc(order_engine=eng)
        _, lead = bot_lead(s)
        d, order = eng.create_order(
            "ORD-B1", "BOT", 15, "USD", customer_id="cust-ke-1",
            country="KE", country_source="kyc_record",
            item_id="bot_trial", now=T0)
        self.assertTrue(d.allowed, d.reasons)
        s.link_order(lead.lead_id, "ORD-B1", customer_id="cust-ke-1",
                     now=T0)
        eng.begin_payment("ORD-B1", now=T0)
        pay_verified(eng.ledger, "ORD-B1", "pay_b", 15, "USD", "BOT",
                     "cust-ke-1", "KE", "kyc_record")
        # Payment verified hai par order CONFIRMED nahi: PAID BLOCK.
        d, lead = s.mark_paid(lead.lead_id, "ORD-B1", "pay_b", now=T0)
        self.assertEqual(d.status, WAIT)
        self.assertEqual(lead.status, NEW)
        d, _ = eng.confirm_order("ORD-B1", "pay_b", now=T0)
        self.assertTrue(d.allowed, d.reasons)
        d, lead = s.mark_paid(lead.lead_id, "ORD-B1", "pay_b", now=T0)
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(lead.status, PAID)


class TestConsentFollowup(unittest.TestCase):
    def test_consent_bina_followup_block(self):
        s = svc()
        _, lead = kgf_lead(s)  # enquiry consent nahi hai
        d, records = s.schedule_followups(lead.lead_id, now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertEqual(records, [])

    def test_consent_se_followup_queue(self):
        s = svc()
        _, lead = kgf_lead(s, marketing_consent=True)
        d, records = s.schedule_followups(lead.lead_id, now=T0)
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(len(records), 3)
        self.assertTrue(all(r.status == QUEUED for r in records))

    def test_opt_out_par_queued_followup_band(self):
        s = svc()
        _, lead = kgf_lead(s, marketing_consent=True)
        s.schedule_followups(lead.lead_id, now=T0)
        d = s.set_marketing_consent(lead.lead_id, False, now=T0)
        self.assertTrue(d.allowed, d.reasons)
        rows = s.notifications.records(project="KGF",
                                       customer_id=lead.lead_id)
        self.assertTrue(rows)
        self.assertTrue(all(r["status"] == BLOCKED for r in rows))

    def test_paid_par_followup_band(self):
        s = svc()
        _, lead = kgf_lead(s, marketing_consent=True)
        s.schedule_followups(lead.lead_id, now=T0)
        s.link_order(lead.lead_id, "ORD-K1", customer_id="cust-in-1",
                     now=T0)
        s.ledger.register_order("ORD-K1", "KGF", 99, "INR",
                                customer_id="cust-in-1", country="IN",
                                country_source="server_record", now=T0)
        pay_verified(s.ledger, "ORD-K1", "pay_1", 99, "INR", "KGF",
                     "cust-in-1", "IN", "server_record")
        d, _ = s.mark_paid(lead.lead_id, "ORD-K1", "pay_1", now=T0)
        self.assertTrue(d.allowed, d.reasons)
        rows = s.notifications.records(project="KGF",
                                       customer_id=lead.lead_id)
        self.assertTrue(all(r["status"] == BLOCKED for r in rows))
        d, _ = s.schedule_followups(lead.lead_id, now=T0)
        self.assertEqual(d.status, BLOCK)


class TestReportAndPrivacy(unittest.TestCase):
    def test_zero_report_saaf_zero(self):
        s = LeadService()
        report = s.report()
        for proj in ("KGF", "HUB", "BOT"):
            self.assertEqual(report[proj]["enquiry"], 0)
            self.assertEqual(report[proj]["demo"], 0)
            self.assertEqual(report[proj]["paid"], 0)
            self.assertEqual(report[proj]["paid_rate"], 0.0)

    def test_report_ginati_utm(self):
        s = svc()
        kgf_lead(s, utm_source="youtube")
        kgf_lead(s, contact="ravi@example.com", utm_source="youtube",
                 now=T0 + 1)
        kgf_lead(s, contact="meena@example.com", now=T0 + 2)
        report = s.report("KGF")["KGF"]
        self.assertEqual(report["enquiry"], 3)
        self.assertEqual(report["utm_source_counts"]["youtube"], 2)
        self.assertEqual(report["utm_source_counts"]["direct"], 1)
        self.assertEqual(report["open"], 3)

    def test_public_contact_mask_audit_mein_pii_nahi(self):
        s = svc()
        _, lead = kgf_lead(s)
        public = s.leads("KGF")[0]
        self.assertNotIn("asha@example.com", str(public))
        self.assertEqual(public["contact"], "as***@example.com")
        self.assertNotIn("asha@example.com", str(s.audit_log()))
        self.assertNotIn("Asha Verma", str(s.audit_log()))
        self.assertEqual(mask_contact("+919876543210"), "***3210")
        self.assertEqual(normalize_contact(" +91 98765-43210 "),
                         "+919876543210")


if __name__ == "__main__":
    unittest.main()

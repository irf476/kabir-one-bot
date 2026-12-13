"""Legal Compliance + Privacy + Security + Audit test (Step 107).

Sab MOCK/in-memory hai: asal data, secret, network kuch nahi.
Bot India paper OFF + LIVE OFF barkarar, teeno approval ke baad
bhi LIVE is register se nahi khulta.
"""
import os
import sys
import unittest
from datetime import datetime
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from integrations.compliance import (  # noqa: E402
    APPROVAL_BROKER, APPROVAL_LEGAL, APPROVAL_OWNER, AuditLog,
    ComplianceService, DRAFT, MARKETING, PUBLISHED, SUPERSEDED,
    TRANSACTIONAL, secret_reason)
from integrations.core import ALLOW, BLOCK, DISABLED  # noqa: E402
from integrations.country_access import CountryAccessGate  # noqa: E402
from integrations.notifications import NotificationService  # noqa: E402

IST = ZoneInfo("Asia/Kolkata")
T0 = datetime(2026, 12, 12, 12, 0, tzinfo=IST).timestamp()
DAY = 86400


def published_doc(svc, project="KGF", doc_type="terms",
                  content="shartein v1"):
    d, doc = svc.create_document(
        project, doc_type, content=content, actor_role="ADMIN",
        actor="admin-1", now=T0)
    assert d.allowed, d.reasons
    d = svc.approve_document(doc.document_id, actor_role="ADMIN",
                             approval_ref="legal-review-1", now=T0)
    assert d.allowed, d.reasons
    d = svc.publish_document(doc.document_id, actor_role="OWNER",
                             owner_approval_ref="owner-ok-1", now=T0)
    assert d.allowed, d.reasons
    return doc


def approve_country(svc, country="KE", expires=T0 + 365 * DAY):
    for kind in (APPROVAL_LEGAL, APPROVAL_BROKER, APPROVAL_OWNER):
        d = svc.record_country_approval(
            country, kind, ref=f"{kind}-ref-{country}",
            expires_at=expires, actor_role="OWNER", now=T0)
        assert d.allowed, d.reasons


class LegalDocumentTest(unittest.TestCase):
    def setUp(self):
        self.svc = ComplianceService()

    def test_draft_approved_published_flow(self):
        doc = published_doc(self.svc)
        self.assertEqual(doc.status, PUBLISHED)
        self.assertEqual(doc.version, 1)
        self.assertIs(self.svc.published_document("KGF", "terms"), doc)

    def test_publish_bina_owner_block(self):
        d, doc = self.svc.create_document(
            "HUB", "privacy", content="privacy v1",
            actor_role="ADMIN", now=T0)
        self.svc.approve_document(doc.document_id, actor_role="ADMIN",
                                  approval_ref="lr-1", now=T0)
        for role in ("ADMIN", "SUPPORT", "DEVELOPER", "CUSTOMER"):
            d = self.svc.publish_document(
                doc.document_id, actor_role=role,
                owner_approval_ref="x", now=T0)
            self.assertEqual(d.status, BLOCK, role)
        self.assertEqual(doc.status, "approved")

    def test_publish_bina_owner_ref_block(self):
        d, doc = self.svc.create_document(
            "BOT", "risk_disclosure", content="risk v1",
            actor_role="OWNER", now=T0)
        self.svc.approve_document(doc.document_id, actor_role="OWNER",
                                  approval_ref="lr-1", now=T0)
        d = self.svc.publish_document(doc.document_id,
                                      actor_role="OWNER",
                                      owner_approval_ref="  ", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_draft_seedha_publish_block(self):
        d, doc = self.svc.create_document(
            "KGF", "refund", content="refund v1",
            actor_role="ADMIN", now=T0)
        self.assertEqual(doc.status, DRAFT)
        d = self.svc.publish_document(doc.document_id,
                                      actor_role="OWNER",
                                      owner_approval_ref="ok", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_naya_version_purana_record_barkarar(self):
        v1 = published_doc(self.svc, content="shartein v1")
        v2 = published_doc(self.svc, content="shartein v2 badli")
        self.assertEqual(v2.version, 2)
        self.assertEqual(v1.status, SUPERSEDED)
        self.assertIsNotNone(v1.superseded_at)
        rows = self.svc.documents("KGF", "terms")
        self.assertEqual([d.version for d in rows], [1, 2])
        self.assertIs(self.svc.published_document("KGF", "terms"), v2)

    def test_project_alag_mix_block(self):
        doc = published_doc(self.svc, project="KGF")
        self.assertIsNone(self.svc.document(doc.document_id, "HUB"))
        self.assertEqual(self.svc.documents("HUB"), [])
        self.assertIsNone(self.svc.published_document("BOT", "terms"))

    def test_content_store_nahi_sirf_hash(self):
        doc = published_doc(self.svc, content="gupt shartein text")
        self.assertEqual(len(doc.content_hash), 64)
        self.assertNotIn("gupt", str(doc.public()))

    def test_same_content_dobara_block(self):
        published_doc(self.svc, content="ek hi text")
        d, doc = self.svc.create_document(
            "KGF", "terms", content="ek hi text",
            actor_role="ADMIN", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(doc)

    def test_support_draft_nahi_bana_sakta(self):
        d, _ = self.svc.create_document(
            "KGF", "terms", content="x", actor_role="SUPPORT", now=T0)
        self.assertEqual(d.status, BLOCK)


class ConsentTest(unittest.TestCase):
    def setUp(self):
        self.notif = NotificationService(
            CountryAccessGate(permitted_bot_countries={"KE"}))
        self.svc = ComplianceService(notifications=self.notif)

    def test_marketing_transactional_alag(self):
        self.svc.record_consent("cust-1", "KGF", MARKETING, True,
                                source="website form", now=T0)
        self.assertTrue(self.svc.can_contact("cust-1", "KGF", MARKETING))
        # Transactional ka apna record alag hai.
        self.assertIsNone(
            self.svc.consent_state("cust-1", "KGF", TRANSACTIONAL))
        self.svc.record_consent("cust-1", "KGF", MARKETING, False,
                                source="STOP reply", now=T0 + 10)
        self.assertFalse(self.svc.can_contact("cust-1", "KGF", MARKETING))
        # Marketing band se transactional band nahi hota.
        self.assertTrue(
            self.svc.can_contact("cust-1", "KGF", TRANSACTIONAL))

    def test_consent_wapas_queued_marketing_turant_band(self):
        self.svc.record_consent("cust-2", "KGF", MARKETING, True,
                                source="form", now=T0)
        d, rec = self.notif.queue_message(
            "cust-2", "KGF", "kgf_offer_update", {"name": "Test"},
            country="IN", country_source="server_record", now=T0)
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(rec.status, "queued")
        self.svc.record_consent("cust-2", "KGF", MARKETING, False,
                                source="STOP", now=T0 + 5)
        self.assertEqual(rec.status, "blocked")
        self.assertFalse(self.notif.has_consent("cust-2", "KGF"))

    def test_bina_source_consent_block(self):
        d = self.svc.record_consent("cust-3", "HUB", MARKETING, True,
                                    source=" ", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_consent_project_alag(self):
        self.svc.record_consent("cust-4", "KGF", MARKETING, True,
                                source="form", now=T0)
        self.assertFalse(self.svc.can_contact("cust-4", "HUB", MARKETING))
        self.assertFalse(self.svc.can_contact("cust-4", "BOT", MARKETING))

    def test_consent_itihaas_barkarar(self):
        self.svc.record_consent("cust-5", "BOT", MARKETING, True,
                                source="form", now=T0)
        self.svc.record_consent("cust-5", "BOT", MARKETING, False,
                                source="STOP", now=T0 + 1)
        history = self.svc.consent_history("cust-5", "BOT")
        self.assertEqual([e.granted for e in history], [True, False])


class RetentionTest(unittest.TestCase):
    def setUp(self):
        self.svc = ComplianceService()
        d, _ = self.svc.register_data_record(
            "REC-1", "KGF", "enquiry", customer_id="cust-1",
            retention_days=30, created_at=T0)
        assert d.allowed, d.reasons

    def test_samay_se_pehle_delete_block(self):
        due = self.svc.retention_due(now=T0 + 29 * DAY)
        self.assertEqual(due["delete_review"], [])
        d = self.svc.delete_data_record("REC-1", actor_role="ADMIN",
                                        now=T0 + 29 * DAY)
        self.assertEqual(d.status, BLOCK)

    def test_samay_poora_review_list_aur_delete(self):
        due = self.svc.retention_due(now=T0 + 31 * DAY)
        self.assertEqual([r.record_id for r in due["delete_review"]],
                         ["REC-1"])
        d = self.svc.delete_data_record("REC-1", actor_role="ADMIN",
                                        now=T0 + 31 * DAY)
        self.assertTrue(d.allowed, d.reasons)
        due = self.svc.retention_due(now=T0 + 32 * DAY)
        self.assertEqual(due["delete_review"], [])

    def test_legal_hold_delete_block(self):
        self.svc.set_legal_hold("REC-1", True, actor_role="ADMIN",
                                hold_ref="case-7", now=T0)
        due = self.svc.retention_due(now=T0 + 31 * DAY)
        self.assertEqual(due["delete_review"], [])
        self.assertEqual([r.record_id for r in due["legal_hold"]],
                         ["REC-1"])
        d = self.svc.delete_data_record("REC-1", actor_role="OWNER",
                                        now=T0 + 31 * DAY)
        self.assertEqual(d.status, BLOCK)

    def test_hold_sirf_owner_hataye(self):
        self.svc.set_legal_hold("REC-1", True, actor_role="ADMIN",
                                hold_ref="case-7", now=T0)
        d = self.svc.set_legal_hold("REC-1", False,
                                    actor_role="ADMIN", now=T0)
        self.assertEqual(d.status, BLOCK)
        d = self.svc.set_legal_hold("REC-1", False,
                                    actor_role="OWNER", now=T0)
        self.assertTrue(d.allowed, d.reasons)
        d = self.svc.delete_data_record("REC-1", actor_role="ADMIN",
                                        now=T0 + 31 * DAY)
        self.assertTrue(d.allowed, d.reasons)

    def test_retention_project_alag(self):
        self.svc.register_data_record(
            "REC-2", "HUB", "booking", retention_days=10,
            created_at=T0)
        due = self.svc.retention_due(now=T0 + 31 * DAY, project="HUB")
        self.assertEqual([r.record_id for r in due["delete_review"]],
                         ["REC-2"])


class IncidentAuditTest(unittest.TestCase):
    def setUp(self):
        self.svc = ComplianceService()

    def test_incident_flow(self):
        d, inc = self.svc.report_incident(
            "BOT", "high", "login par ajeeb koshish", "jaanch chalu",
            reported_by="admin-1", now=T0)
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(inc.status, "open")
        d = self.svc.update_incident(inc.incident_id, "closed", now=T0)
        self.assertEqual(d.status, BLOCK)          # ulta kadam
        self.svc.update_incident(inc.incident_id, "investigating",
                                 now=T0 + 1)
        d = self.svc.update_incident(inc.incident_id, "resolved",
                                     now=T0 + 2)
        self.assertEqual(d.status, BLOCK)          # resolution lazmi
        d = self.svc.update_incident(
            inc.incident_id, "resolved",
            resolution="rate limit lagaya, koshish band", now=T0 + 2)
        self.assertTrue(d.allowed, d.reasons)
        d = self.svc.update_incident(inc.incident_id, "closed",
                                     now=T0 + 3)
        self.assertTrue(d.allowed, d.reasons)

    def test_incident_secret_record_nahi(self):
        d, inc = self.svc.report_incident(
            "KGF", "critical", "data leak",
            "password=abc123 mila", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(inc)
        self.assertEqual(self.svc.incidents(), [])

    def test_secret_reason_key_aur_text(self):
        self.assertTrue(secret_reason({"api_key": "xyz"}))
        self.assertTrue(secret_reason({"nested": {"otp": "123456"}}))
        self.assertTrue(secret_reason("token: abc"))
        self.assertEqual(secret_reason({"note": "aam jaankari"}), "")

    def test_audit_hash_chain_verify(self):
        published_doc(self.svc)
        self.svc.record_consent("cust-1", "KGF", MARKETING, True,
                                source="form", now=T0)
        self.assertTrue(self.svc.audit.verify())
        entries = self.svc.audit.entries()
        self.assertGreaterEqual(len(entries), 4)
        self.assertEqual(entries[0].prev_hash, AuditLog.GENESIS)
        self.assertEqual(entries[1].prev_hash, entries[0].entry_hash)

    def test_audit_badlaav_pakda_jaata(self):
        log = AuditLog()
        log.append("admin", "pehla", "KGF", {"n": 1}, now=T0)
        log.append("admin", "doosra", "KGF", {"n": 2}, now=T0 + 1)
        self.assertTrue(log.verify())
        # Beech ki entry chupke se badli jaye to chain tootegi.
        log._entries[0] = log._entries[0].__class__(
            **{**log._entries[0].__dict__, "detail": {"n": 999}})
        self.assertFalse(log.verify())

    def test_audit_secret_block_aur_copy_surakshit(self):
        log = AuditLog()
        d, entry = log.append("admin", "x", "KGF",
                              {"password": "abc"}, now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(entry)
        log.append("admin", "sahi", "KGF", {"n": 1}, now=T0)
        copy = log.entries()
        copy.clear()                       # copy saaf, asal barkarar
        self.assertEqual(len(log.entries()), 1)
        self.assertFalse(hasattr(log, "delete"))
        self.assertFalse(hasattr(log, "update"))


class CountryApprovalTest(unittest.TestCase):
    def setUp(self):
        self.svc = ComplianceService()

    def test_bina_approval_desh_band(self):
        d = self.svc.bot_country_status("KE", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_ek_approval_se_desh_nahi_khulta(self):
        self.svc.record_country_approval(
            "KE", APPROVAL_LEGAL, ref="legal-1",
            expires_at=T0 + 365 * DAY, actor_role="ADMIN", now=T0)
        d = self.svc.bot_country_status("KE", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertIn("broker_written", " ".join(d.reasons))

    def test_teeno_approval_desh_allow_live_phir_bhi_off(self):
        approve_country(self.svc, "KE")
        d = self.svc.bot_country_status("KE", now=T0)
        self.assertEqual(d.status, ALLOW)
        live = self.svc.bot_live_status("KE", now=T0)
        self.assertEqual(live.status, DISABLED)

    def test_ek_desh_approval_worldwide_nahi(self):
        approve_country(self.svc, "KE")
        for country in ("ZA", "AE", "GB", "US"):
            d = self.svc.bot_country_status(country, now=T0)
            self.assertEqual(d.status, BLOCK, country)

    def test_expiry_par_desh_band(self):
        approve_country(self.svc, "KE", expires=T0 + 30 * DAY)
        self.assertEqual(
            self.svc.bot_country_status("KE", now=T0 + 29 * DAY).status,
            ALLOW)
        d = self.svc.bot_country_status("KE", now=T0 + 31 * DAY)
        self.assertEqual(d.status, BLOCK)
        self.assertIn("expire", " ".join(d.reasons))

    def test_revoke_par_desh_band(self):
        approve_country(self.svc, "KE")
        d = self.svc.revoke_country_approval(
            "KE", APPROVAL_BROKER, actor_role="ADMIN", now=T0)
        self.assertEqual(d.status, BLOCK)          # sirf OWNER
        d = self.svc.revoke_country_approval(
            "KE", APPROVAL_BROKER, actor_role="OWNER", now=T0)
        self.assertTrue(d.allowed, d.reasons)
        self.assertEqual(
            self.svc.bot_country_status("KE", now=T0).status, BLOCK)

    def test_india_teeno_approval_par_bhi_band(self):
        approve_country(self.svc, "IN")
        d = self.svc.bot_country_status("IN", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertIn("paper OFF", " ".join(d.reasons))
        self.assertEqual(
            self.svc.bot_live_status("IN", now=T0).status, BLOCK)

    def test_owner_approval_sirf_owner_record(self):
        d = self.svc.record_country_approval(
            "KE", APPROVAL_OWNER, ref="owner-1",
            expires_at=T0 + DAY, actor_role="ADMIN", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_bina_ref_approval_block(self):
        d = self.svc.record_country_approval(
            "KE", APPROVAL_BROKER, ref=" ",
            expires_at=T0 + DAY, actor_role="OWNER", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_summary_alag_alag(self):
        published_doc(self.svc, project="KGF")
        approve_country(self.svc, "KE")
        summary = self.svc.summary(now=T0)
        self.assertEqual(summary["KGF"]["documents_published"], 1)
        self.assertEqual(summary["HUB"]["documents_published"], 0)
        self.assertEqual(summary["bot_countries"]["KE"], ALLOW)
        self.assertEqual(summary["bot_india"], BLOCK)
        self.assertTrue(summary["audit_chain_valid"])


if __name__ == "__main__":
    unittest.main()

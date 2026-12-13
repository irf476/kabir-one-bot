"""Audit Evidence Vault + Change Approval test (Step 109).

Sab MOCK/in-memory hai: asal deploy, secret, network kuch nahi.
Bina OWNER manzoori badlav live nahi; CODED/TESTED/DEPLOYED/
LIVE_VERIFIED chaaron alag; Kabir sign-off bina live ghoshna nahi.
"""
import os
import sys
import unittest
from datetime import datetime
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from integrations.audit_vault import (  # noqa: E402
    AuditVaultService, CHANGE_APPLIED, CHANGE_APPROVED,
    CHANGE_PROPOSED, CHANGE_REJECTED, CODED, DEPLOYED,
    LIVE_VERIFIED, TESTED, content_hash)
from integrations.core import ALLOW, BLOCK  # noqa: E402

IST = ZoneInfo("Asia/Kolkata")
T0 = datetime(2026, 12, 13, 0, 30, tzinfo=IST).timestamp()
H1 = content_hash("pehle wala code")
H2 = content_hash("baad wala code")
H3 = content_hash("test report")


def propose(svc, cid="chg-1", project="BOT", **kw):
    args = dict(actor="rahbar", actor_role="DEVELOPER",
                before_hash=H1, after_hash=H2, now=T0)
    args.update(kw)
    return svc.propose_change(cid, project, "code",
                              "country gate joda", **args)


def approved_change(svc, cid="chg-1", project="BOT"):
    d, rec = propose(svc, cid, project)
    assert d.allowed, d.reasons
    d = svc.approve_change(cid, actor="kabir", actor_role="OWNER",
                           approval_ref="kabir-haan-13dec", now=T0)
    assert d.allowed, d.reasons
    return rec


def version(svc, vid="ver-1", project="BOT", change_ids=None):
    d, rec = svc.register_version(
        vid, project, "code", "v1.0", actor="rahbar",
        actor_role="DEVELOPER", change_ids=change_ids or [], now=T0)
    assert d.allowed, d.reasons
    return rec


def tested_version(svc, vid="ver-1", project="BOT", change_ids=None):
    rec = version(svc, vid, project, change_ids)
    d = svc.advance_version(
        vid, TESTED, actor="rahbar", actor_role="DEVELOPER",
        evidence_ref="TEST-REPORT.md", test_pass=35, test_fail=0,
        now=T0)
    assert d.allowed, d.reasons
    return rec


def deployed_version(svc, vid="ver-1", project="BOT",
                     change_ids=None):
    rec = tested_version(svc, vid, project, change_ids)
    d = svc.advance_version(
        vid, DEPLOYED, actor="rahbar", actor_role="ADMIN",
        evidence_ref="deploy-log-1", approval_ref="kabir-haan-13dec",
        now=T0)
    assert d.allowed, d.reasons
    return rec


class ChangeApprovalTest(unittest.TestCase):
    def setUp(self):
        self.svc = AuditVaultService()

    def test_propose_record_hashes(self):
        d, rec = propose(self.svc)
        self.assertTrue(d.allowed)
        self.assertEqual(rec.status, CHANGE_PROPOSED)
        self.assertEqual(rec.before_hash, H1)
        self.assertEqual(rec.after_hash, H2)

    def test_owner_approve_then_apply(self):
        rec = approved_change(self.svc)
        self.assertEqual(rec.status, CHANGE_APPROVED)
        self.assertEqual(rec.approved_by, "kabir")
        d = self.svc.mark_change_applied(
            "chg-1", actor="rahbar", actor_role="DEVELOPER", now=T0)
        self.assertTrue(d.allowed)
        self.assertEqual(rec.status, CHANGE_APPLIED)

    def test_non_owner_approve_block(self):
        propose(self.svc)
        for role in ("ADMIN", "DEVELOPER", "SUPPORT", "AUDITOR",
                     "CUSTOMER"):
            d = self.svc.approve_change(
                "chg-1", actor="x", actor_role=role,
                approval_ref="ref-1", now=T0)
            self.assertEqual(d.status, BLOCK, role)
        self.assertEqual(self.svc.change("chg-1").status,
                         CHANGE_PROPOSED)

    def test_approve_bina_ref_block(self):
        propose(self.svc)
        d = self.svc.approve_change(
            "chg-1", actor="kabir", actor_role="OWNER",
            approval_ref="", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_apply_bina_manzoori_block(self):
        propose(self.svc)
        d = self.svc.mark_change_applied(
            "chg-1", actor="rahbar", actor_role="DEVELOPER", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_reject_terminal(self):
        propose(self.svc)
        d = self.svc.reject_change(
            "chg-1", actor="kabir", actor_role="OWNER",
            approval_ref="kabir-na-13dec", now=T0)
        self.assertTrue(d.allowed)
        self.assertEqual(self.svc.change("chg-1").status,
                         CHANGE_REJECTED)
        d = self.svc.approve_change(
            "chg-1", actor="kabir", actor_role="OWNER",
            approval_ref="ref", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_same_hash_block(self):
        d, rec = propose(self.svc, after_hash=H1)
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(rec)

    def test_bad_hash_block(self):
        d, _ = propose(self.svc, before_hash="chhota")
        self.assertEqual(d.status, BLOCK)

    def test_unknown_project_component_role_block(self):
        d, _ = propose(self.svc, project="XXX")
        self.assertEqual(d.status, BLOCK)
        d, _ = self.svc.propose_change(
            "c2", "BOT", "rocket", "t", actor="r",
            actor_role="DEVELOPER", before_hash=H1, after_hash=H2,
            now=T0)
        self.assertEqual(d.status, BLOCK)
        d, _ = propose(self.svc, actor_role="CUSTOMER")
        self.assertEqual(d.status, BLOCK)

    def test_duplicate_idempotent_conflict_block(self):
        _, first = propose(self.svc)
        d, again = propose(self.svc)
        self.assertTrue(d.allowed)
        self.assertIs(again, first)
        d, _ = propose(self.svc, after_hash=H3)
        self.assertEqual(d.status, BLOCK)

    def test_secret_title_block_no_record(self):
        d, rec = self.svc.propose_change(
            "chg-s", "BOT", "config", "api_key=abc123 lagaya",
            actor="r", actor_role="DEVELOPER", before_hash=H1,
            after_hash=H2, now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(self.svc.change("chg-s"))

    def test_evidence_attach(self):
        approved_change(self.svc)
        d = self.svc.attach_evidence(
            "chg-1", "RISK-REPORT-12DEC.md", H3, actor="rahbar",
            actor_role="DEVELOPER", now=T0)
        self.assertTrue(d.allowed)
        self.assertIn(("RISK-REPORT-12DEC.md", H3),
                      self.svc.change("chg-1").evidence)
        d = self.svc.attach_evidence(
            "chg-1", "x.md", "bad", actor="rahbar",
            actor_role="DEVELOPER", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_project_separation(self):
        propose(self.svc, "chg-bot", "BOT")
        propose(self.svc, "chg-kgf", "KGF")
        self.assertEqual(len(self.svc.changes("BOT")), 1)
        self.assertEqual(len(self.svc.changes("KGF")), 1)
        self.assertEqual(len(self.svc.changes("HUB")), 0)


class VersionStageTest(unittest.TestCase):
    def setUp(self):
        self.svc = AuditVaultService()

    def test_register_coded_only(self):
        rec = version(self.svc)
        self.assertEqual(rec.stage, CODED)
        self.assertTrue(self.svc.can_claim("ver-1", CODED).allowed)
        for stage in (TESTED, DEPLOYED, LIVE_VERIFIED):
            self.assertEqual(
                self.svc.can_claim("ver-1", stage).status, BLOCK)

    def test_skip_stage_block(self):
        version(self.svc)
        d = self.svc.advance_version(
            "ver-1", DEPLOYED, actor="r", actor_role="ADMIN",
            evidence_ref="log", approval_ref="ref", now=T0)
        self.assertEqual(d.status, BLOCK)
        d = self.svc.advance_version(
            "ver-1", LIVE_VERIFIED, actor="r", actor_role="OWNER",
            evidence_ref="log", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_tested_needs_counts_and_zero_fail(self):
        version(self.svc)
        d = self.svc.advance_version(
            "ver-1", TESTED, actor="r", actor_role="DEVELOPER",
            evidence_ref="report.md", now=T0)
        self.assertEqual(d.status, BLOCK)
        d = self.svc.advance_version(
            "ver-1", TESTED, actor="r", actor_role="DEVELOPER",
            evidence_ref="report.md", test_pass=34, test_fail=1,
            now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertEqual(self.svc.version("ver-1").stage, CODED)

    def test_tested_ok_claims(self):
        rec = tested_version(self.svc)
        self.assertEqual(rec.test_pass, 35)
        self.assertTrue(self.svc.can_claim("ver-1", TESTED).allowed)
        self.assertEqual(
            self.svc.can_claim("ver-1", DEPLOYED).status, BLOCK)

    def test_deployed_needs_owner_ref_and_evidence(self):
        tested_version(self.svc)
        d = self.svc.advance_version(
            "ver-1", DEPLOYED, actor="r", actor_role="ADMIN",
            evidence_ref="log", now=T0)
        self.assertEqual(d.status, BLOCK)
        d = self.svc.advance_version(
            "ver-1", DEPLOYED, actor="r", actor_role="ADMIN",
            approval_ref="kabir-haan", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_deployed_unapproved_change_block(self):
        propose(self.svc, "chg-1")  # manzoori nahi mili
        tested_version(self.svc, change_ids=["chg-1"])
        d = self.svc.advance_version(
            "ver-1", DEPLOYED, actor="r", actor_role="ADMIN",
            evidence_ref="log", approval_ref="kabir-haan", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_deployed_approved_change_ok(self):
        approved_change(self.svc)
        rec = deployed_version(self.svc, change_ids=["chg-1"])
        self.assertEqual(rec.stage, DEPLOYED)
        self.assertEqual(
            self.svc.can_claim("ver-1", LIVE_VERIFIED).status, BLOCK)

    def test_version_cross_project_change_block(self):
        propose(self.svc, "chg-kgf", "KGF")
        d, rec = self.svc.register_version(
            "ver-x", "BOT", "code", "v9", actor="r",
            actor_role="DEVELOPER", change_ids=["chg-kgf"], now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(rec)

    def test_version_duplicate(self):
        version(self.svc)
        d, again = self.svc.register_version(
            "ver-1", "BOT", "code", "v1.0", actor="r",
            actor_role="DEVELOPER", now=T0)
        self.assertTrue(d.allowed)
        d, _ = self.svc.register_version(
            "ver-1", "BOT", "code", "v2.0", actor="r",
            actor_role="DEVELOPER", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_backward_stage_block(self):
        tested_version(self.svc)
        d = self.svc.advance_version(
            "ver-1", CODED, actor="r", actor_role="DEVELOPER",
            evidence_ref="x", now=T0)
        self.assertEqual(d.status, BLOCK)


class SignOffLiveTest(unittest.TestCase):
    def setUp(self):
        self.svc = AuditVaultService()

    def test_signoff_owner_only(self):
        version(self.svc)
        for role in ("ADMIN", "DEVELOPER", "SUPPORT"):
            d, _ = self.svc.record_signoff(
                f"so-{role}", "BOT", "ver-1", actor="x",
                actor_role=role, ref="haan", now=T0)
            self.assertEqual(d.status, BLOCK, role)
        d, rec = self.svc.record_signoff(
            "so-1", "BOT", "ver-1", actor="kabir",
            actor_role="OWNER", ref="kabir-haan-13dec-chat", now=T0)
        self.assertTrue(d.allowed)
        self.assertIsNotNone(rec)

    def test_signoff_unknown_subject_block(self):
        d, _ = self.svc.record_signoff(
            "so-1", "BOT", "ver-gayab", actor="kabir",
            actor_role="OWNER", ref="haan", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_signoff_cross_project_block(self):
        version(self.svc, "ver-kgf", "KGF")
        d, _ = self.svc.record_signoff(
            "so-1", "BOT", "ver-kgf", actor="kabir",
            actor_role="OWNER", ref="haan", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_live_verified_bina_signoff_block(self):
        deployed_version(self.svc)
        d = self.svc.advance_version(
            "ver-1", LIVE_VERIFIED, actor="r", actor_role="OWNER",
            evidence_ref="live-check-1", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertEqual(self.svc.version("ver-1").stage, DEPLOYED)

    def test_declare_live_bina_signoff_block(self):
        deployed_version(self.svc)
        d = self.svc.declare_live(
            "ver-1", actor="r", actor_role="OWNER", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_full_live_flow(self):
        approved_change(self.svc)
        rec = deployed_version(self.svc, change_ids=["chg-1"])
        d, _ = self.svc.record_signoff(
            "so-1", "BOT", "ver-1", actor="kabir",
            actor_role="OWNER", ref="kabir-haan-13dec-chat",
            scope="live ghoshna", now=T0)
        self.assertTrue(d.allowed)
        # Sign-off ke baad bhi jaanch saboot lazmi hai.
        d = self.svc.advance_version(
            "ver-1", LIVE_VERIFIED, actor="r", actor_role="ADMIN",
            now=T0)
        self.assertEqual(d.status, BLOCK)
        d = self.svc.advance_version(
            "ver-1", LIVE_VERIFIED, actor="r", actor_role="ADMIN",
            evidence_ref="live-check-13dec", now=T0)
        self.assertTrue(d.allowed)
        self.assertEqual(rec.stage, LIVE_VERIFIED)
        d = self.svc.declare_live(
            "ver-1", actor="rahbar", actor_role="ADMIN", now=T0)
        self.assertTrue(d.allowed)
        self.assertTrue(
            self.svc.can_claim("ver-1", LIVE_VERIFIED).allowed)


class ChainSummaryTest(unittest.TestCase):
    def setUp(self):
        self.svc = AuditVaultService()

    def test_chain_verify_and_tamper_detect(self):
        approved_change(self.svc)
        deployed_version(self.svc, change_ids=["chg-1"])
        self.assertTrue(self.svc.verify_chain())
        entries = self.svc.audit._entries
        victim = entries[1]
        object.__setattr__(victim, "action", "badla_hua")
        self.assertFalse(self.svc.verify_chain())

    def test_blocked_attempts_in_audit(self):
        propose(self.svc)
        self.svc.approve_change(
            "chg-1", actor="x", actor_role="ADMIN",
            approval_ref="ref", now=T0)
        actions = [e.action for e in self.svc.audit.entries()]
        self.assertIn("change_decide_blocked", actions)
        self.assertTrue(self.svc.verify_chain())

    def test_summary_zero_honest(self):
        s = self.svc.summary("BOT")
        self.assertEqual(s["changes"], 0)
        self.assertEqual(s["versions"], 0)
        self.assertEqual(s["live_verified"], 0)
        self.assertEqual(s["owner_signoffs"], 0)
        self.assertTrue(s["chain_ok"])

    def test_summary_counts(self):
        approved_change(self.svc)
        propose(self.svc, "chg-2")
        deployed_version(self.svc, change_ids=["chg-1"])
        s = self.svc.summary("BOT")
        self.assertEqual(s["changes"], 2)
        self.assertEqual(s["changes_approved"], 1)
        self.assertEqual(s["changes_pending"], 1)
        self.assertEqual(s["versions_by_stage"][DEPLOYED], 1)
        self.assertEqual(s["live_verified"], 0)

    def test_secret_in_signoff_ref_block(self):
        version(self.svc)
        d, _ = self.svc.record_signoff(
            "so-1", "BOT", "ver-1", actor="kabir",
            actor_role="OWNER", ref="token=abc123", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(self.svc.signoff_for("ver-1", "BOT"))


if __name__ == "__main__":
    unittest.main()

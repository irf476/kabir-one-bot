"""Cloud Monitoring + Backup + Disaster Recovery + Health test (Step 108).

Sab MOCK/in-memory hai: asal network, server, secret kuch nahi.
Jhootha UP kabhi nahi, restore test bina backup taiyaar nahi.
"""
import hashlib
import os
import sys
import unittest
from datetime import datetime
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from integrations.core import ALLOW, BLOCK  # noqa: E402
from integrations.health import (  # noqa: E402
    ALERT_DOWN, ALERT_MISSED, ALERT_OPEN, ALERT_RESOLVED, DOWN,
    HealthService, UNKNOWN, UP)

IST = ZoneInfo("Asia/Kolkata")
T0 = datetime(2026, 12, 12, 12, 0, tzinfo=IST).timestamp()
HOUR = 3600
DAY = 86400
HASH1 = hashlib.sha256(b"mock-backup-1").hexdigest()
HASH2 = hashlib.sha256(b"mock-backup-2").hexdigest()


def target(svc, project="BOT", kind="website", name="bot site",
           hours=5, now=T0):
    d, t = svc.register_target(project, kind, name,
                               interval_hours=hours,
                               actor_role="DEVELOPER",
                               actor="dev-1", now=now)
    assert d.allowed, d.reasons
    return t


def check(svc, t, status, now, **kw):
    kw.setdefault("source", "mock-checker")
    if status == UP:
        kw.setdefault("response_ms", 120)
    return svc.record_check(t.target_id, status, actor_role="DEVELOPER",
                            actor="dev-1", now=now, **kw)


def backup(svc, project="BOT", what="database", digest=HASH1, now=T0):
    d, b = svc.register_backup(project, what, digest, size_bytes=1024,
                               location_label="mock-store",
                               actor_role="ADMIN", actor="admin-1",
                               now=now)
    assert d.allowed, d.reasons
    return b


class TargetRegisterTest(unittest.TestCase):
    def setUp(self):
        self.svc = HealthService()

    def test_register_ok_default_5_ghante(self):
        t = target(self.svc)
        self.assertEqual(t.interval_seconds, 5 * HOUR)
        self.assertEqual(t.last_status, UNKNOWN)

    def test_antaral_4_se_6_ghante_bandha(self):
        for bura in (1, 3.9, 6.1, 24):
            d, t = self.svc.register_target(
                "BOT", "app", f"app-{bura}", interval_hours=bura,
                actor_role="ADMIN", now=T0)
            self.assertEqual(d.status, BLOCK, bura)
            self.assertIsNone(t)
        for sahi in (4, 6):
            d, t = self.svc.register_target(
                "BOT", "app", f"app-{sahi}", interval_hours=sahi,
                actor_role="ADMIN", now=T0)
            self.assertEqual(d.status, ALLOW, sahi)

    def test_anjaan_project_aur_kism_block(self):
        d, _ = self.svc.register_target("XXX", "website", "x",
                                        actor_role="ADMIN", now=T0)
        self.assertEqual(d.status, BLOCK)
        d, _ = self.svc.register_target("BOT", "server", "x",
                                        actor_role="ADMIN", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_duplicate_target_block(self):
        target(self.svc)
        d, t = self.svc.register_target("BOT", "website", "bot site",
                                        actor_role="ADMIN", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(t)
        # Doosre project mein wahi naam alag hai, chalega.
        d, t = self.svc.register_target("KGF", "website", "bot site",
                                        actor_role="ADMIN", now=T0)
        self.assertEqual(d.status, ALLOW)

    def test_support_customer_register_block(self):
        for role in ("SUPPORT", "AUDITOR", "CUSTOMER", ""):
            d, _ = self.svc.register_target(
                "BOT", "website", f"site-{role}", actor_role=role,
                now=T0)
            self.assertEqual(d.status, BLOCK, role)


class HealthCheckTest(unittest.TestCase):
    def setUp(self):
        self.svc = HealthService()
        self.t = target(self.svc)

    def test_kabhi_check_nahi_unknown_up_nahi(self):
        st = self.svc.current_status(self.t.target_id, now=T0)
        self.assertEqual(st["status"], UNKNOWN)

    def test_up_bina_jawab_samay_block(self):
        d, c = self.svc.record_check(self.t.target_id, UP,
                                     source="mock-checker",
                                     actor_role="DEVELOPER", now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(c)
        self.assertEqual(
            self.svc.current_status(self.t.target_id, now=T0)["status"],
            UNKNOWN)

    def test_up_http_500_ke_saath_block(self):
        d, _ = check(self.svc, self.t, UP, T0, http_status=500)
        self.assertEqual(d.status, BLOCK)

    def test_up_saboot_ke_saath_darj(self):
        d, c = check(self.svc, self.t, UP, T0, http_status=200)
        self.assertEqual(d.status, ALLOW)
        st = self.svc.current_status(self.t.target_id, now=T0 + HOUR)
        self.assertEqual(st["status"], UP)
        self.assertEqual(st["last_response_ms"], 120)

    def test_source_khali_block(self):
        d, _ = self.svc.record_check(self.t.target_id, DOWN, source="",
                                     actor_role="DEVELOPER", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_lagatar_down_par_alert_duplicate_nahi(self):
        check(self.svc, self.t, DOWN, T0)
        self.assertEqual(self.svc.alerts(open_only=True), [])
        check(self.svc, self.t, DOWN, T0 + HOUR)
        khule = self.svc.alerts(open_only=True)
        self.assertEqual(len(khule), 1)
        self.assertEqual(khule[0].kind, ALERT_DOWN)
        check(self.svc, self.t, DOWN, T0 + 2 * HOUR)
        self.assertEqual(len(self.svc.alerts(open_only=True)), 1)
        self.assertEqual(self.t.consecutive_down, 3)

    def test_up_aane_par_alert_band_ginati_reset(self):
        check(self.svc, self.t, DOWN, T0)
        check(self.svc, self.t, DOWN, T0 + HOUR)
        check(self.svc, self.t, UP, T0 + 2 * HOUR)
        self.assertEqual(self.svc.alerts(open_only=True), [])
        self.assertEqual(self.svc.alerts()[0].status, ALERT_RESOLVED)
        self.assertEqual(self.t.consecutive_down, 0)

    def test_unknown_ginati_na_badhaaye_na_reset(self):
        check(self.svc, self.t, DOWN, T0)
        check(self.svc, self.t, UNKNOWN, T0 + HOUR)
        self.assertEqual(self.t.consecutive_down, 1)
        check(self.svc, self.t, DOWN, T0 + 2 * HOUR)
        self.assertEqual(len(self.svc.alerts(open_only=True)), 1)

    def test_purana_check_naya_banakar_block(self):
        check(self.svc, self.t, UP, T0 + 2 * HOUR)
        d, _ = check(self.svc, self.t, UP, T0)
        self.assertEqual(d.status, BLOCK)

    def test_secret_note_block(self):
        d, _ = check(self.svc, self.t, DOWN, T0,
                     note="password=hunter2")
        self.assertEqual(d.status, BLOCK)
        self.assertEqual(self.svc.checks(), [])

    def test_purana_check_sthiti_unknown(self):
        check(self.svc, self.t, UP, T0)
        # 5 ghante antaral + 1 ghante grace se zyada purana.
        st = self.svc.current_status(self.t.target_id,
                                     now=T0 + 7 * HOUR)
        self.assertEqual(st["status"], UNKNOWN)

    def test_summary_project_alag(self):
        kgf = target(self.svc, project="KGF", name="kgf site")
        check(self.svc, self.t, UP, T0)
        check(self.svc, kgf, DOWN, T0)
        bot = self.svc.summary("BOT", now=T0)
        self.assertEqual((bot["up"], bot["down"], bot["total"]),
                         (1, 0, 1))
        saara = self.svc.summary(now=T0)
        self.assertEqual((saara["up"], saara["down"], saara["total"]),
                         (1, 1, 2))


class ScheduleTest(unittest.TestCase):
    def setUp(self):
        self.svc = HealthService()
        self.t = target(self.svc)

    def test_agla_check_hisaab(self):
        # Kabhi check nahi: turant due.
        self.assertEqual(self.svc.next_check_due(self.t.target_id), T0)
        check(self.svc, self.t, UP, T0)
        self.assertEqual(self.svc.next_check_due(self.t.target_id),
                         T0 + 5 * HOUR)

    def test_chhoota_check_alert_ek_baar(self):
        check(self.svc, self.t, UP, T0)
        # Due T0+5h, grace 1h: T0+6h tak alert nahi.
        self.assertEqual(self.svc.check_schedule(now=T0 + 6 * HOUR), [])
        khule = self.svc.check_schedule(now=T0 + 7 * HOUR)
        self.assertEqual(len(khule), 1)
        self.assertEqual(khule[0].kind, ALERT_MISSED)
        self.assertEqual(khule[0].status, ALERT_OPEN)
        # Dobara chalane par duplicate nahi.
        self.assertEqual(self.svc.check_schedule(now=T0 + 8 * HOUR), [])
        self.assertEqual(len(self.svc.alerts(open_only=True)), 1)

    def test_check_aane_par_missed_alert_band(self):
        self.svc.check_schedule(now=T0 + 2 * HOUR)
        self.assertEqual(len(self.svc.alerts(open_only=True)), 1)
        check(self.svc, self.t, UP, T0 + 2 * HOUR)
        self.assertEqual(self.svc.alerts(open_only=True), [])


class BackupTest(unittest.TestCase):
    def setUp(self):
        self.svc = HealthService()

    def test_backup_darj_restore_bina_taiyaar_nahi(self):
        b = backup(self.svc)
        st = self.svc.backup_state(b, now=T0)
        self.assertFalse(st["ready"])
        self.assertEqual(st["state"], "unverified")
        self.assertFalse(self.svc.backup_readiness("BOT", now=T0)["ready"])

    def test_galat_hash_aur_khali_size_block(self):
        d, _ = self.svc.register_backup("BOT", "database", "abc",
                                        size_bytes=10,
                                        actor_role="ADMIN", now=T0)
        self.assertEqual(d.status, BLOCK)
        d, _ = self.svc.register_backup("BOT", "database", HASH1,
                                        size_bytes=0,
                                        actor_role="ADMIN", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_wahi_backup_dobara_block(self):
        backup(self.svc)
        d, _ = self.svc.register_backup("BOT", "database", HASH1,
                                        size_bytes=2048,
                                        actor_role="ADMIN", now=T0)
        self.assertEqual(d.status, BLOCK)
        # Doosre project mein wahi hash alag record hai.
        d, _ = self.svc.register_backup("HUB", "database", HASH1,
                                        size_bytes=2048,
                                        actor_role="ADMIN", now=T0)
        self.assertEqual(d.status, ALLOW)

    def test_restore_fail_taiyaar_nahi_pass_taiyaar(self):
        b = backup(self.svc)
        d, _ = self.svc.record_restore_test(
            b.backup_id, "fail", tested_by="dev-1",
            actor_role="DEVELOPER", now=T0 + HOUR)
        self.assertEqual(d.status, ALLOW)
        self.assertFalse(self.svc.backup_state(b, now=T0 + HOUR)["ready"])
        self.svc.record_restore_test(b.backup_id, "pass",
                                     tested_by="dev-1",
                                     actor_role="DEVELOPER",
                                     now=T0 + 2 * HOUR)
        self.assertTrue(self.svc.backup_state(b, now=T0 + 2 * HOUR)["ready"])
        self.assertTrue(
            self.svc.backup_readiness("BOT", now=T0 + 2 * HOUR)["ready"])

    def test_purana_backup_taiyaar_nahi(self):
        b = backup(self.svc)
        self.svc.record_restore_test(b.backup_id, "pass",
                                     tested_by="dev-1",
                                     actor_role="DEVELOPER", now=T0)
        st = self.svc.backup_state(b, now=T0 + 8 * DAY)
        self.assertFalse(st["ready"])
        self.assertEqual(st["state"], "stale")

    def test_restore_test_niyam_block(self):
        b = backup(self.svc, now=T0 + DAY)
        # Backup banne se pehle ka test BLOCK.
        d, _ = self.svc.record_restore_test(
            b.backup_id, "pass", tested_by="dev-1",
            actor_role="DEVELOPER", now=T0)
        self.assertEqual(d.status, BLOCK)
        # Jaanchne wala khali BLOCK.
        d, _ = self.svc.record_restore_test(
            b.backup_id, "pass", tested_by="",
            actor_role="DEVELOPER", now=T0 + DAY)
        self.assertEqual(d.status, BLOCK)
        # Anjaan backup BLOCK.
        d, _ = self.svc.record_restore_test(
            "BKP-9999", "pass", tested_by="dev-1",
            actor_role="DEVELOPER", now=T0 + DAY)
        self.assertEqual(d.status, BLOCK)

    def test_har_what_ka_aakhri_backup_taiyaar_lazmi(self):
        db = backup(self.svc, what="database", digest=HASH1)
        self.svc.record_restore_test(db.backup_id, "pass",
                                     tested_by="dev-1",
                                     actor_role="DEVELOPER", now=T0)
        backup(self.svc, what="files", digest=HASH2)
        # files ka restore test nahi hua: poora project taiyaar nahi.
        taiyaari = self.svc.backup_readiness("BOT", now=T0)
        self.assertFalse(taiyaari["ready"])
        self.assertEqual(len(taiyaari["items"]), 2)


class RecoveryPlanTest(unittest.TestCase):
    def setUp(self):
        self.svc = HealthService()

    def plan(self, project="BOT"):
        d, p = self.svc.set_recovery_plan(
            project, ["website", "payment", "enquiry_form"],
            rto_minutes=60, rpo_minutes=300,
            actor_role="OWNER", actor="owner", now=T0)
        assert d.allowed, d.reasons
        return p

    def test_plan_darj_kram_rto_rpo(self):
        p = self.plan()
        self.assertEqual(p.priority_services[0], "website")
        self.assertEqual(p.rto_seconds, 3600)
        self.assertEqual(p.rpo_seconds, 5 * 3600)

    def test_plan_niyam_block(self):
        d, _ = self.svc.set_recovery_plan("BOT", [], rto_minutes=60,
                                          rpo_minutes=60,
                                          actor_role="OWNER", now=T0)
        self.assertEqual(d.status, BLOCK)
        d, _ = self.svc.set_recovery_plan(
            "BOT", ["website", "Website"], rto_minutes=60,
            rpo_minutes=60, actor_role="OWNER", now=T0)
        self.assertEqual(d.status, BLOCK)
        d, _ = self.svc.set_recovery_plan("BOT", ["website"],
                                          rto_minutes=0, rpo_minutes=60,
                                          actor_role="OWNER", now=T0)
        self.assertEqual(d.status, BLOCK)
        d, _ = self.svc.set_recovery_plan("BOT", ["website"],
                                          rto_minutes=60, rpo_minutes=60,
                                          actor_role="SUPPORT", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_bina_plan_recovery_taiyaar_nahi(self):
        st = self.svc.recovery_status("BOT", now=T0)
        self.assertFalse(st["ready"])
        d, _ = self.svc.record_restore_drill("BOT", "pass",
                                             actor_role="ADMIN", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_drill_fail_safal_restore_nahi_badalta(self):
        self.plan()
        self.svc.record_restore_drill("BOT", "pass",
                                      actor_role="ADMIN", now=T0)
        self.svc.record_restore_drill("BOT", "fail",
                                      actor_role="ADMIN",
                                      now=T0 + DAY)
        p = self.svc.recovery_plan("BOT")
        self.assertEqual(p.last_successful_restore_at, T0)
        self.assertEqual(p.last_drill_result, "fail")

    def test_plan_badle_safal_restore_saboot_barkarar(self):
        self.plan()
        self.svc.record_restore_drill("BOT", "pass",
                                      actor_role="ADMIN", now=T0)
        self.plan()
        self.assertEqual(
            self.svc.recovery_plan("BOT").last_successful_restore_at, T0)

    def test_recovery_taiyaar_teeno_shart_par(self):
        self.plan()
        # Backup/drill bina taiyaar nahi.
        self.assertFalse(self.svc.recovery_status("BOT", now=T0)["ready"])
        b = backup(self.svc)
        self.svc.record_restore_test(b.backup_id, "pass",
                                     tested_by="dev-1",
                                     actor_role="DEVELOPER", now=T0)
        # Drill bina abhi bhi taiyaar nahi.
        self.assertFalse(self.svc.recovery_status("BOT", now=T0)["ready"])
        self.svc.record_restore_drill("BOT", "pass",
                                      actor_role="ADMIN", now=T0)
        st = self.svc.recovery_status("BOT", now=T0)
        self.assertTrue(st["ready"], st["reasons"])
        self.assertEqual(st["priority_services"][0], "website")

    def test_purani_drill_recovery_taiyaar_nahi(self):
        self.plan()
        b = backup(self.svc, now=T0 + 100 * DAY)
        self.svc.record_restore_test(b.backup_id, "pass",
                                     tested_by="dev-1",
                                     actor_role="DEVELOPER",
                                     now=T0 + 100 * DAY)
        self.svc.record_restore_drill("BOT", "pass",
                                      actor_role="ADMIN", now=T0)
        st = self.svc.recovery_status("BOT", now=T0 + 100 * DAY)
        self.assertFalse(st["ready"])

    def test_project_alag_plan_backup(self):
        self.plan("KGF")
        self.assertIsNone(self.svc.recovery_plan("BOT"))
        backup(self.svc, project="KGF")
        self.assertEqual(self.svc.backups("BOT"), [])
        self.assertFalse(self.svc.backup_readiness("BOT", now=T0)["ready"])


class AuditTest(unittest.TestCase):
    def test_audit_chain_barkarar_secret_bina(self):
        svc = HealthService()
        t = target(svc)
        check(svc, t, DOWN, T0)
        check(svc, t, DOWN, T0 + HOUR)
        b = backup(svc)
        svc.record_restore_test(b.backup_id, "pass", tested_by="dev-1",
                                actor_role="DEVELOPER", now=T0)
        self.assertTrue(svc.audit.verify())
        actions = [e.action for e in svc.audit.entries("BOT")]
        self.assertIn("health_alert_open", actions)
        self.assertIn("backup_restore_test", actions)


if __name__ == "__main__":
    unittest.main()

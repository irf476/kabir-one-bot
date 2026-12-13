"""Secure Login + RBAC + auth/consent country gate test (Step 101).

Sab MOCK/in-memory hai: asal server nahi, asal payment nahi, LIVE
DISABLED. Mock permitted KE sirf test ke liye hai; asal permitted
list aaj khali hai.
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from integrations.auth import (  # noqa: E402
    ADMIN, AUDITOR, CUSTOMER, DEVELOPER, OWNER, SUPPORT,
    P_BROKER_LIVE_ACCESS, P_BROKER_LIVE_SETTINGS, P_CODE_STAGING,
    P_CUSTOMER_SUPPORT, P_CUSTOMER_VIEW, P_DASHBOARD_VIEW_OWN,
    P_PERMISSION_CHANGE, P_REFUND_PROCESS, P_REPORTS_VIEW,
    P_SUBSCRIPTION_EDIT, P_SUBSCRIPTION_VIEW, ROLE_PERMISSIONS,
    AuthService, permissions_for)
from integrations.backend import Backend  # noqa: E402
from integrations.core import ALLOW, BLOCK, DISABLED  # noqa: E402
from integrations.country_access import (  # noqa: E402
    ApprovalRecord, CountryAccessGate)

PASS = "demo-pass-123"
KE_GATE = CountryAccessGate(permitted_bot_countries={"KE"})


def bot_ke_user(auth, email="ke@example.com"):
    ok, cid = auth.register(email, PASS, "KE", product="BOT",
                            country_source="kyc_record")
    assert ok, cid
    return cid


class TestRolePermissions(unittest.TestCase):
    def setUp(self):
        self.auth = AuthService()

    def test_six_roles_table_mein(self):
        self.assertEqual(set(ROLE_PERMISSIONS),
                         {OWNER, ADMIN, SUPPORT, DEVELOPER, AUDITOR,
                          CUSTOMER})

    def test_support_ko_band_kaam_nahi(self):
        for perm in (P_REFUND_PROCESS, P_SUBSCRIPTION_EDIT,
                     P_PERMISSION_CHANGE, P_BROKER_LIVE_ACCESS,
                     P_BROKER_LIVE_SETTINGS):
            self.assertEqual(self.auth.authorize(SUPPORT, perm).status,
                             BLOCK, perm)
        self.assertEqual(
            self.auth.authorize(SUPPORT, P_CUSTOMER_SUPPORT).status, ALLOW)

    def test_developer_ko_band_kaam_nahi(self):
        for perm in (P_REFUND_PROCESS, P_SUBSCRIPTION_EDIT,
                     P_PERMISSION_CHANGE, P_BROKER_LIVE_ACCESS,
                     P_BROKER_LIVE_SETTINGS, P_CUSTOMER_VIEW):
            self.assertEqual(self.auth.authorize(DEVELOPER, perm).status,
                             BLOCK, perm)
        self.assertEqual(
            self.auth.authorize(DEVELOPER, P_CODE_STAGING).status, ALLOW)

    def test_auditor_read_only(self):
        for perm in permissions_for(AUDITOR):
            self.assertTrue(perm.endswith(".view"), perm)
        self.assertEqual(
            self.auth.authorize(AUDITOR, P_REPORTS_VIEW).status, ALLOW)
        self.assertEqual(
            self.auth.authorize(AUDITOR, P_SUBSCRIPTION_EDIT).status, BLOCK)

    def test_admin_approved_ops_live_nahi(self):
        self.assertEqual(
            self.auth.authorize(ADMIN, P_REFUND_PROCESS).status, ALLOW)
        self.assertEqual(
            self.auth.authorize(ADMIN, P_SUBSCRIPTION_EDIT).status, ALLOW)
        for perm in (P_PERMISSION_CHANGE, P_BROKER_LIVE_ACCESS,
                     P_BROKER_LIVE_SETTINGS):
            self.assertEqual(self.auth.authorize(ADMIN, perm).status,
                             BLOCK, perm)

    def test_customer_sirf_apna(self):
        self.assertEqual(self.auth.authorize(
            CUSTOMER, P_DASHBOARD_VIEW_OWN).status, ALLOW)
        for perm in (P_CUSTOMER_VIEW, P_SUBSCRIPTION_VIEW,
                     P_REFUND_PROCESS, P_PERMISSION_CHANGE):
            self.assertEqual(self.auth.authorize(CUSTOMER, perm).status,
                             BLOCK, perm)

    def test_unknown_role_permission_block(self):
        self.assertEqual(self.auth.authorize("SUPERUSER",
                                             P_CUSTOMER_VIEW).status, BLOCK)
        self.assertEqual(self.auth.authorize(OWNER, "sab.kuch").status,
                         BLOCK)
        self.assertEqual(self.auth.authorize("", P_CUSTOMER_VIEW).status,
                         BLOCK)


class TestLiveSettingsGate(unittest.TestCase):
    def setUp(self):
        self.auth = AuthService()

    def test_owner_bina_record_disabled(self):
        d = self.auth.authorize_live_settings(OWNER, country="KE")
        self.assertEqual(d.status, DISABLED)

    def test_owner_adhoora_record_disabled(self):
        rec = ApprovalRecord("BOT", "KE",
                             broker_written_approval_ref="broker-1")
        d = self.auth.authorize_live_settings(
            OWNER, country="KE", approval_record=rec)
        self.assertEqual(d.status, DISABLED)

    def test_non_owner_record_ke_saath_bhi_block(self):
        rec = ApprovalRecord("BOT", "KE", "broker-1", "legal-1", "owner-1")
        for role in (ADMIN, SUPPORT, DEVELOPER, AUDITOR, CUSTOMER):
            d = self.auth.authorize_live_settings(
                role, country="KE", approval_record=rec)
            self.assertEqual(d.status, BLOCK, role)

    def test_owner_teeno_record_mock_allow(self):
        # Mock record sirf test ke liye; asal approval aaj 0 hai.
        rec = ApprovalRecord("BOT", "KE", "broker-1", "legal-1", "owner-1")
        d = self.auth.authorize_live_settings(
            OWNER, country="KE", approval_record=rec)
        self.assertEqual(d.status, ALLOW)

    def test_owner_galat_country_record_disabled(self):
        rec = ApprovalRecord("BOT", "ZA", "broker-1", "legal-1", "owner-1")
        d = self.auth.authorize_live_settings(
            OWNER, country="KE", approval_record=rec)
        self.assertEqual(d.status, DISABLED)

    def test_deployment_approval_bina_band(self):
        self.assertEqual(
            self.auth.authorize_deployment(DEVELOPER).status, BLOCK)
        self.assertEqual(self.auth.authorize_deployment(
            DEVELOPER, approval_ref="appr-1").status, ALLOW)
        self.assertEqual(
            self.auth.authorize_deployment(SUPPORT, "appr-1").status, BLOCK)
        self.assertEqual(
            self.auth.authorize_deployment(OWNER).status, ALLOW)


class TestAuthCountryGate(unittest.TestCase):
    def test_bot_india_register_block_seedhi_call(self):
        auth = AuthService()
        ok, reason = auth.register("in@example.com", PASS, "IN",
                                   product="BOT",
                                   country_source="server_record")
        self.assertFalse(ok)
        self.assertIn("India mein band", reason)

    def test_default_register_block(self):
        # Kuch na do to BOT/IN/client_claim = BLOCK.
        ok, _ = AuthService().register("x@example.com", PASS)
        self.assertFalse(ok)

    def test_client_claim_block(self):
        auth = AuthService(country_gate=KE_GATE)
        ok, reason = auth.register("ke@example.com", PASS, "KE",
                                   product="BOT",
                                   country_source="client_claim")
        self.assertFalse(ok)
        self.assertIn("not trusted", reason)

    def test_unknown_country_block(self):
        auth = AuthService(country_gate=KE_GATE)
        ok, _ = auth.register("zz@example.com", PASS, "ZZ", product="BOT",
                              country_source="kyc_record")
        self.assertFalse(ok)
        ok, _ = auth.register("no@example.com", PASS, "", product="BOT",
                              country_source="kyc_record")
        self.assertFalse(ok)

    def test_kgf_hub_india_pehle_jaisa(self):
        auth = AuthService()
        for product in ("KGF", "HUB"):
            ok, cid = auth.register("%s@example.com" % product.lower(),
                                    PASS, "IN", product=product,
                                    country_source="server_record")
            self.assertTrue(ok, product)
            ok, r = auth.login("%s@example.com" % product.lower(), PASS)
            self.assertTrue(ok, product)
            self.assertEqual(r["role"], CUSTOMER)

    def test_bot_ke_mock_register_login_consent(self):
        auth = AuthService(country_gate=KE_GATE)
        cid = bot_ke_user(auth)
        ok, r = auth.login("ke@example.com", PASS)
        self.assertTrue(ok)
        self.assertEqual(auth.authenticate(r["session_token"]), cid)
        self.assertEqual(auth.grant_consent(cid, "v1").status, ALLOW)
        self.assertEqual(auth.consent_status(cid)["consent"], "granted")
        self.assertEqual(auth.revoke_consent(cid).status, ALLOW)
        self.assertEqual(auth.consent_status(cid)["consent"], "revoked")

    def test_legacy_bot_india_user_login_consent_block(self):
        # Purana record seedha daala gaya (register gate se pehle ka):
        # login-onboarding aur consent dono BLOCK hone chahiye.
        auth = AuthService()
        ok, cid = auth._create_user("legacy@example.com", PASS, "IN",
                                    CUSTOMER, "BOT", "server_record", 0.0)
        self.assertTrue(ok)
        ok, r = auth.login("legacy@example.com", PASS)
        self.assertFalse(ok)
        self.assertEqual(r["gate_status"], BLOCK)
        self.assertEqual(r["live_status"], "DISABLED")
        self.assertEqual(auth.grant_consent(cid).status, BLOCK)
        # Revoke phir bhi khula hai.
        self.assertEqual(auth.revoke_consent(cid).status, ALLOW)

    def test_unknown_customer_consent_block(self):
        self.assertEqual(AuthService().grant_consent("CUST-XXXX").status,
                         BLOCK)


class TestStaffAndSessions(unittest.TestCase):
    def setUp(self):
        self.auth = AuthService(country_gate=KE_GATE)

    def test_public_register_staff_nahi_banta(self):
        cid = bot_ke_user(self.auth)
        self.assertEqual(self.auth.role_of(cid), CUSTOMER)

    def test_staff_sirf_owner_bana_sakta(self):
        ok, _ = self.auth.create_staff_user(
            ADMIN, "s@example.com", PASS, SUPPORT)
        self.assertFalse(ok)
        ok, cid = self.auth.create_staff_user(
            OWNER, "s@example.com", PASS, SUPPORT)
        self.assertTrue(ok)
        self.assertEqual(self.auth.role_of(cid), SUPPORT)
        # Staff operator login: customer country gate nahi lagta.
        ok, r = self.auth.login("s@example.com", PASS)
        self.assertTrue(ok)
        self.assertEqual(r["role"], SUPPORT)
        info = self.auth.session_info(r["session_token"])
        self.assertIn(P_CUSTOMER_SUPPORT, info["permissions"])
        self.assertNotIn(P_REFUND_PROCESS, info["permissions"])

    def test_change_role_session_radd(self):
        _, cid = self.auth.create_staff_user(
            OWNER, "d@example.com", PASS, DEVELOPER)
        _, r = self.auth.login("d@example.com", PASS)
        token = r["session_token"]
        self.assertEqual(self.auth.authenticate(token), cid)
        ok, _ = self.auth.change_role(ADMIN, "d@example.com", ADMIN)
        self.assertFalse(ok)
        ok, _ = self.auth.change_role(OWNER, "d@example.com", AUDITOR)
        self.assertTrue(ok)
        self.assertIsNone(self.auth.authenticate(token))

    def test_session_expiry_logout(self):
        bot_ke_user(self.auth)
        _, r = self.auth.login("ke@example.com", PASS, now=1000.0)
        token = r["session_token"]
        self.assertIsNotNone(self.auth.authenticate(token, now=1001.0))
        self.assertIsNone(
            self.auth.authenticate(token, now=r["expires_at"] + 1))
        _, r = self.auth.login("ke@example.com", PASS)
        self.assertTrue(self.auth.logout(r["session_token"]))
        self.assertIsNone(self.auth.authenticate(r["session_token"]))

    def test_reset_password_purane_session_radd(self):
        bot_ke_user(self.auth)
        _, r1 = self.auth.login("ke@example.com", PASS)
        _, r2 = self.auth.login("ke@example.com", PASS)
        ok, _ = self.auth.reset_password(
            "ke@example.com", "naya-pass-456", current_password="galat")
        self.assertFalse(ok)
        ok, _ = self.auth.reset_password(
            "ke@example.com", "naya-pass-456", current_password=PASS)
        self.assertTrue(ok)
        self.assertIsNone(self.auth.authenticate(r1["session_token"]))
        self.assertIsNone(self.auth.authenticate(r2["session_token"]))
        ok, _ = self.auth.login("ke@example.com", PASS)
        self.assertFalse(ok)
        ok, _ = self.auth.login("ke@example.com", "naya-pass-456")
        self.assertTrue(ok)

    def test_staff_reset_support_nahi_admin_haan(self):
        bot_ke_user(self.auth)
        ok, _ = self.auth.reset_password(
            "ke@example.com", "naya-pass-456", actor_role=SUPPORT)
        self.assertFalse(ok)
        ok, _ = self.auth.reset_password(
            "ke@example.com", "naya-pass-456", actor_role=ADMIN)
        self.assertTrue(ok)

    def test_password_plain_store_nahi_reset_baad_bhi(self):
        bot_ke_user(self.auth)
        self.auth.reset_password("ke@example.com", "naya-pass-456",
                                 current_password=PASS)
        user = self.auth._users["ke@example.com"]
        self.assertNotIn(b"naya-pass-456", user.password_hash)
        self.assertNotIn(PASS.encode(), user.password_hash)
        self.assertEqual(len(user.salt), 16)


class TestBackendWiring(unittest.TestCase):
    def test_backend_bot_india_register_login_band(self):
        b = Backend()
        s, r = b.dispatch("POST", "/auth/register",
                          {"email": "in@example.com", "password": PASS},
                          server_context={"product": "BOT",
                                          "country": "IN",
                                          "country_source": "server_record"})
        self.assertEqual(s, 403)
        self.assertEqual(r["live_status"], "DISABLED")

    def test_backend_kgf_india_login_role(self):
        b = Backend()
        s, _ = b.dispatch("POST", "/auth/register",
                          {"email": "kgf@example.com", "password": PASS},
                          server_context={"product": "KGF",
                                          "country": "IN",
                                          "country_source": "server_record"})
        self.assertEqual(s, 201)
        s, r = b.dispatch("POST", "/auth/login",
                          {"email": "kgf@example.com", "password": PASS})
        self.assertEqual(s, 200)
        self.assertEqual(r["role"], CUSTOMER)

    def test_backend_bot_ke_consent_flow(self):
        b = Backend(country_gate=CountryAccessGate(
            permitted_bot_countries={"KE"}))
        s, r = b.dispatch("POST", "/auth/register",
                          {"email": "ke@example.com", "password": PASS},
                          server_context={"product": "BOT",
                                          "country": "KE",
                                          "country_source": "kyc_record"})
        self.assertEqual(s, 201)
        cid = r["customer_id"]
        s, r = b.dispatch("POST", "/consent",
                          {"customer_id": cid, "action": "grant"})
        self.assertEqual((s, r["consent"]), (200, "granted"))
        self.assertEqual(b.auth.consent_status(cid)["consent"], "granted")


if __name__ == "__main__":
    unittest.main()

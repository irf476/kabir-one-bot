"""CountryAccessGate test — DENY_UNTIL_APPROVED, bina network/secret.
Chalao: python3 -m unittest discover -s integrations/tests -v
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from integrations.country_access import (  # noqa: E402
    ADS, ALLOW, BLOCK, BOT, DISABLED, ENQUIRY, HUB, KGF, ONBOARDING,
    PAYMENT, REGISTRATION, SOURCE_KYC_RECORD, SOURCE_SERVER_RECORD,
    TRADING_LIVE, TRADING_PAPER, WAIT, ApprovalRecord, CountryAccessGate)

SRC = SOURCE_KYC_RECORD


class TestBotIndiaBand(unittest.TestCase):
    def test_bot_in_har_action_block(self):
        gate = CountryAccessGate(permitted_bot_countries={"KE", "IN"})
        for action in (ENQUIRY, REGISTRATION, ONBOARDING, PAYMENT, ADS,
                       TRADING_PAPER):
            d = gate.check(BOT, action, "IN", source=SRC)
            self.assertEqual(d.status, BLOCK, action)
            self.assertFalse(d.allowed)
            self.assertTrue(d.reasons)

    def test_bot_in_live_disabled(self):
        d = CountryAccessGate().check(BOT, TRADING_LIVE, "IN", source=SRC)
        self.assertIn(d.status, (BLOCK, DISABLED))
        self.assertFalse(d.live_enabled)

    def test_bot_in_aadha_approval_raasta_nahi(self):
        # Sirf owner approval hai, legal nahi — phir bhi BLOCK.
        gate = CountryAccessGate(approvals=[ApprovalRecord(
            BOT, "IN", owner_approval_ref="owner-note-1")])
        d = gate.check(BOT, REGISTRATION, "IN", source=SRC)
        self.assertEqual(d.status, BLOCK)


class TestBotWorldwide(unittest.TestCase):
    def test_unknown_country_block(self):
        gate = CountryAccessGate(permitted_bot_countries={"KE"})
        for cc in ("", "ZZ", "XX", "UNKNOWN", "K"):
            d = gate.check(BOT, ENQUIRY, cc, source=SRC)
            self.assertEqual(d.status, BLOCK, cc)

    def test_permitted_enquiry_allow_par_live_disabled(self):
        gate = CountryAccessGate(permitted_bot_countries={"KE"})
        d = gate.check(BOT, ENQUIRY, "KE", source=SRC)
        self.assertEqual(d.status, ALLOW)
        live = gate.check(BOT, TRADING_LIVE, "KE", source=SRC)
        self.assertEqual(live.status, DISABLED)
        self.assertFalse(live.live_enabled)

    def test_non_permitted_country_block(self):
        gate = CountryAccessGate(permitted_bot_countries={"KE"})
        d = gate.check(BOT, ENQUIRY, "ZA", source=SRC)
        self.assertEqual(d.status, BLOCK)
        self.assertIn("DENY_UNTIL_APPROVED", " ".join(d.reasons))

    def test_default_gate_bot_kahin_allow_nahi(self):
        gate = CountryAccessGate()
        for cc in ("KE", "ZA", "AE", "GB", "US"):
            self.assertNotEqual(
                gate.check(BOT, ENQUIRY, cc, source=SRC).status, ALLOW)

    def test_restricted_country_disabled(self):
        gate = CountryAccessGate(permitted_bot_countries={"IR"})
        d = gate.check(BOT, ENQUIRY, "IR", source=SRC)
        self.assertEqual(d.status, DISABLED)


class TestLiveApprovalGate(unittest.TestCase):
    def test_approval_bina_live_kabhi_allow_nahi(self):
        # Permitted list + aadhe approvals bhi LIVE nahi kholte.
        for rec in (None,
                    ApprovalRecord(BOT, "KE",
                                   broker_written_approval_ref="b1"),
                    ApprovalRecord(BOT, "KE",
                                   broker_written_approval_ref="b1",
                                   legal_approval_ref="l1"),
                    ApprovalRecord(BOT, "KE",
                                   legal_approval_ref="l1",
                                   owner_approval_ref="o1")):
            gate = CountryAccessGate(
                permitted_bot_countries={"KE"},
                approvals=[rec] if rec else [])
            d = gate.check(BOT, TRADING_LIVE, "KE", source=SRC)
            self.assertEqual(d.status, DISABLED, rec)
            self.assertFalse(d.live_enabled)

    def test_teeno_approval_par_live_allow(self):
        gate = CountryAccessGate(
            permitted_bot_countries={"KE"},
            approvals=[ApprovalRecord(
                BOT, "KE", broker_written_approval_ref="broker-letter",
                legal_approval_ref="legal-note",
                owner_approval_ref="owner-note")])
        d = gate.check(BOT, TRADING_LIVE, "KE", source=SRC)
        self.assertEqual(d.status, ALLOW)
        self.assertTrue(d.live_enabled)

    def test_teeno_approval_par_bhi_non_permitted_live_band(self):
        gate = CountryAccessGate(approvals=[ApprovalRecord(
            BOT, "ZA", broker_written_approval_ref="b",
            legal_approval_ref="l", owner_approval_ref="o")])
        d = gate.check(BOT, TRADING_LIVE, "ZA", source=SRC)
        self.assertEqual(d.status, DISABLED)


class TestKgfHub(unittest.TestCase):
    def test_kgf_in_allow(self):
        d = CountryAccessGate().check(KGF, REGISTRATION, "IN", source=SRC)
        self.assertEqual(d.status, ALLOW)
        self.assertIn("applicable rules", " ".join(d.reasons))

    def test_hub_in_allow(self):
        d = CountryAccessGate().check(HUB, PAYMENT, "IN", source=SRC)
        self.assertEqual(d.status, ALLOW)

    def test_worldwide_review_wait(self):
        gate = CountryAccessGate()
        for product in (KGF, HUB):
            d = gate.check(product, ENQUIRY, "AE", source=SRC)
            self.assertEqual(d.status, WAIT, product)

    def test_worldwide_review_poora_allow(self):
        gate = CountryAccessGate(reviewed_worldwide_countries={"AE"})
        d = gate.check(HUB, ENQUIRY, "AE", source=SRC)
        self.assertEqual(d.status, ALLOW)


class TestSourceAurMismatch(unittest.TestCase):
    def test_client_claim_block(self):
        gate = CountryAccessGate(permitted_bot_countries={"KE"})
        d = gate.check(BOT, ENQUIRY, "KE", source="client_claim")
        self.assertEqual(d.status, BLOCK)

    def test_server_record_source_chalta_hai(self):
        gate = CountryAccessGate(permitted_bot_countries={"KE"})
        d = gate.check(BOT, ENQUIRY, "KE", source=SOURCE_SERVER_RECORD)
        self.assertEqual(d.status, ALLOW)

    def test_ip_residence_mismatch_wait(self):
        gate = CountryAccessGate(permitted_bot_countries={"KE"})
        d = gate.check(BOT, ENQUIRY, "KE", source=SRC,
                       ip_country="IN", residence_country="KE")
        self.assertEqual(d.status, WAIT)
        self.assertIn("manual review", " ".join(d.reasons))

    def test_billing_mismatch_wait(self):
        gate = CountryAccessGate()
        d = gate.check(KGF, PAYMENT, "IN", source=SRC,
                       ip_country="IN", billing_country="AE")
        self.assertEqual(d.status, WAIT)

    def test_matching_location_allow(self):
        gate = CountryAccessGate(permitted_bot_countries={"KE"})
        d = gate.check(BOT, ENQUIRY, "KE", source=SRC, ip_country="KE",
                       residence_country="KE", billing_country="KE")
        self.assertEqual(d.status, ALLOW)

    def test_unknown_product_action_block(self):
        gate = CountryAccessGate()
        self.assertEqual(gate.check("XYZ", ENQUIRY, "IN",
                                    source=SRC).status, BLOCK)
        self.assertEqual(gate.check(KGF, "xyz", "IN",
                                    source=SRC).status, BLOCK)

    def test_reasons_hamesha_saaf(self):
        gate = CountryAccessGate()
        for args in ((BOT, ENQUIRY, "IN"), (KGF, ENQUIRY, "IN"),
                     (HUB, ENQUIRY, "AE"), (BOT, TRADING_LIVE, "KE")):
            d = gate.check(*args, source=SRC)
            self.assertTrue(d.reasons, args)
            self.assertTrue(all(isinstance(r, str) and r
                                for r in d.reasons))


if __name__ == "__main__":
    unittest.main()

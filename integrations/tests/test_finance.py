"""Central Finance & Settlement test (Step 106).

Sab MOCK/in-memory hai: asal paisa, gateway, bank kuch nahi.
Mock permitted KE sirf test ke liye hai; Bot India band, LIVE
DISABLED barkarar.
"""
import hashlib
import hmac
import json
import os
import sys
import unittest
from datetime import datetime
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from integrations.core import ALLOW, BLOCK, WAIT  # noqa: E402
from integrations.country_access import CountryAccessGate  # noqa: E402
from integrations.finance import FinanceService  # noqa: E402
from integrations.payment_ledger import PaymentLedger, VERIFIED  # noqa: E402

SECRET = "test-secret-demo-only"
KE_GATE = CountryAccessGate(permitted_bot_countries={"KE"})
IST = ZoneInfo("Asia/Kolkata")
# 12 Dec 2026, dopahar IST
T0 = datetime(2026, 12, 12, 12, 0, tzinfo=IST).timestamp()
DAY = "2026-12-12"


def signed(payload):
    raw = json.dumps(payload).encode()
    sig = hmac.new(SECRET.encode(), raw, hashlib.sha256).hexdigest()
    return raw, sig


def verified_payment(ledger, project="KGF", amount=99, currency="INR",
                     order_id="O-K1", payment_id="pay_k1",
                     customer_id="cust-1", country="IN", now=T0):
    d = ledger.register_order(order_id, project, amount, currency,
                              customer_id=customer_id, country=country,
                              country_source="server_record", now=now)
    assert d.allowed, d.reasons
    raw, sig = signed({
        "event": "payment.captured", "order_id": order_id,
        "payment_id": payment_id, "amount": amount, "currency": currency,
        "project": project, "customer_id": customer_id,
        "country": country, "country_source": "server_record"})
    d, entry = ledger.handle_webhook(raw, sig, SECRET, now=now)
    assert d.allowed and entry.status == VERIFIED, d.reasons
    return entry


def hub_payment(ledger, amount=1000, order_id="O-H1", payment_id="pay_h1",
                now=T0):
    return verified_payment(ledger, "HUB", amount, "INR", order_id,
                            payment_id, "cust-h", "IN", now)


def bot_payment(ledger, amount=59, order_id="O-B1", payment_id="pay_b1",
                now=T0):
    return verified_payment(ledger, "BOT", amount, "USD", order_id,
                            payment_id, "cust-b", "KE", now)


def make():
    ledger = PaymentLedger(country_gate=KE_GATE)
    return FinanceService(ledger), ledger


class SlabTest(unittest.TestCase):
    def test_grocery_10_vendor_90(self):
        fin, ledger = make()
        hub_payment(ledger, 1000)
        d, rec = fin.record_hub_commission("pay_h1", "grocery", "ven-1",
                                           now=T0)
        self.assertEqual(d.status, ALLOW)
        self.assertEqual(float(rec.amount), 100.0)
        self.assertEqual(float(rec.vendor_share), 900.0)

    def test_home_15_and_wedding_20(self):
        fin, ledger = make()
        hub_payment(ledger, 1000)
        hub_payment(ledger, 1000, "O-H2", "pay_h2")
        _, r1 = fin.record_hub_commission("pay_h1", "repair", "ven-1", now=T0)
        _, r2 = fin.record_hub_commission("pay_h2", "wedding", "ven-2", now=T0)
        self.assertEqual(float(r1.amount), 150.0)
        self.assertEqual(float(r2.amount), 200.0)

    def test_fixed_slab_alag_rate_block(self):
        fin, ledger = make()
        hub_payment(ledger)
        d, rec = fin.record_hub_commission("pay_h1", "grocery", "ven-1",
                                           rate_percent=15, now=T0)
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(rec)

    def test_special_up_to_25(self):
        fin, ledger = make()
        hub_payment(ledger, 1000)
        hub_payment(ledger, 1000, "O-H2", "pay_h2")
        d, rec = fin.record_hub_commission("pay_h1", "special", "ven-1",
                                           rate_percent=25, now=T0)
        self.assertEqual(d.status, ALLOW)
        self.assertEqual(float(rec.amount), 250.0)
        d, _ = fin.record_hub_commission("pay_h2", "special", "ven-1",
                                         rate_percent=26, now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_special_bina_rate_block(self):
        fin, ledger = make()
        hub_payment(ledger)
        d, _ = fin.record_hub_commission("pay_h1", "special", "ven-1", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_unknown_category_block(self):
        fin, ledger = make()
        hub_payment(ledger)
        d, _ = fin.record_hub_commission("pay_h1", "electronics", "ven-1",
                                         now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_duplicate_commission_block(self):
        fin, ledger = make()
        hub_payment(ledger)
        fin.record_hub_commission("pay_h1", "grocery", "ven-1", now=T0)
        d, _ = fin.record_hub_commission("pay_h1", "grocery", "ven-1", now=T0)
        self.assertEqual(d.status, BLOCK)


class PartnerAffiliateTest(unittest.TestCase):
    def test_hub_partner_25_paid_conversion(self):
        fin, ledger = make()
        hub_payment(ledger, 1000)
        d, rec = fin.record_hub_partner_commission("pay_h1", "par-1", now=T0)
        self.assertEqual(d.status, ALLOW)
        self.assertEqual(float(rec.amount), 250.0)

    def test_partner_31_jan_allow_1_feb_block(self):
        fin, ledger = make()
        hub_payment(ledger, 1000)
        hub_payment(ledger, 1000, "O-H2", "pay_h2")
        last = datetime(2027, 1, 31, 23, 0, tzinfo=IST).timestamp()
        after = datetime(2027, 2, 1, 0, 30, tzinfo=IST).timestamp()
        d, _ = fin.record_hub_partner_commission("pay_h1", "par-1", now=last)
        self.assertEqual(d.status, ALLOW)
        d, rec = fin.record_hub_partner_commission("pay_h2", "par-1",
                                                   now=after)
        self.assertEqual(d.status, BLOCK)
        self.assertIsNone(rec)

    def test_partner_unpaid_pending_block(self):
        fin, ledger = make()
        ledger.register_order("O-H1", "HUB", 1000, "INR",
                              customer_id="c", country="IN",
                              country_source="server_record", now=T0)
        ledger.record_payment("O-H1", "pay_h1", 1000, "INR", project="HUB",
                              customer_id="c", country="IN",
                              country_source="server_record", now=T0)
        d, _ = fin.record_hub_partner_commission("pay_h1", "par-1", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_partner_refunded_payment_block(self):
        fin, ledger = make()
        hub_payment(ledger, 1000)
        ledger.record_refund("pay_h1", "ref_h1", 1000, now=T0)
        d, _ = fin.record_hub_partner_commission("pay_h1", "par-1", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_mix_block_teeno_raaste(self):
        fin, ledger = make()
        hub_payment(ledger)
        bot_payment(ledger)
        verified_payment(ledger)
        # Hub payment par Bot affiliate BLOCK
        d, _ = fin.record_bot_affiliate_commission("pay_h1", "aff-1", 40,
                                                   now=T0)
        self.assertEqual(d.status, BLOCK)
        # Bot payment par Hub partner + Hub commission BLOCK
        d, _ = fin.record_hub_partner_commission("pay_b1", "par-1", now=T0)
        self.assertEqual(d.status, BLOCK)
        d, _ = fin.record_hub_commission("pay_b1", "grocery", "ven-1", now=T0)
        self.assertEqual(d.status, BLOCK)
        # KGF payment par teeno BLOCK
        d, _ = fin.record_hub_commission("pay_k1", "grocery", "ven-1", now=T0)
        self.assertEqual(d.status, BLOCK)
        d, _ = fin.record_bot_affiliate_commission("pay_k1", "aff-1", 40,
                                                   now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_bot_affiliate_alag_record(self):
        fin, ledger = make()
        bot_payment(ledger, 100)
        d, rec = fin.record_bot_affiliate_commission("pay_b1", "aff-1", 40,
                                                     now=T0)
        self.assertEqual(d.status, ALLOW)
        self.assertEqual(rec.kind, "bot_affiliate")
        self.assertEqual(float(rec.amount), 40.0)
        self.assertEqual(float(rec.vendor_share), 0.0)


class IncomeReportTest(unittest.TestCase):
    def test_income_sirf_verified(self):
        fin, ledger = make()
        verified_payment(ledger, amount=99)
        # pending + failed + review income nahi
        for i, status in enumerate(("pending", "failed", "review")):
            oid, pid = f"O-X{i}", f"pay_x{i}"
            ledger.register_order(oid, "KGF", 500, "INR", customer_id="c",
                                  country="IN",
                                  country_source="server_record", now=T0)
            ledger.record_payment(oid, pid, 500, "INR", project="KGF",
                                  status=status, customer_id="c",
                                  country="IN",
                                  country_source="server_record", now=T0)
        rep = fin.daily_report(DAY)
        kgf = rep["projects"]["KGF"]["currencies"]["INR"]
        self.assertEqual(kgf["kul_bikri"], 99.0)
        self.assertEqual(kgf["verified_payment_count"], 1)

    def test_teen_number_alag_hub(self):
        fin, ledger = make()
        hub_payment(ledger, 1000)
        fin.record_hub_commission("pay_h1", "grocery", "ven-1", now=T0)
        fin.record_hub_partner_commission("pay_h1", "par-1", now=T0)
        fin.record_expense("exp-1", "HUB", 30, "INR", "server", now=T0)
        fin.record_settlement("set-1", "HUB", ["pay_h1"], 1000, 980, "INR",
                              fee_amount=20, now=T0)
        hub = fin.daily_report(DAY)["projects"]["HUB"]["currencies"]["INR"]
        self.assertEqual(hub["kul_bikri"], 1000.0)        # kul bikri
        self.assertEqual(hub["bank_mein_aaya"], 980.0)    # bank credit
        # munafa = 100 commission - 250 partner - 30 kharcha
        self.assertEqual(hub["asal_munafa"], -180.0)
        self.assertEqual(hub["vendor_hissa_payable"], 900.0)
        self.assertEqual(len({hub["kul_bikri"], hub["bank_mein_aaya"],
                              hub["asal_munafa"]}), 3)

    def test_kgf_munafa_net_bikri_minus_kharcha(self):
        fin, ledger = make()
        verified_payment(ledger, amount=99)
        ledger.record_refund("pay_k1", "ref_k1", 9, now=T0)
        fin.record_expense("exp-1", "KGF", 10, "INR", "ads-free", now=T0)
        kgf = fin.daily_report(DAY)["projects"]["KGF"]["currencies"]["INR"]
        self.assertEqual(kgf["kul_bikri"], 99.0)
        self.assertEqual(kgf["refund"], 9.0)
        self.assertEqual(kgf["asal_munafa"], 80.0)
        self.assertEqual(kgf["bank_mein_aaya"], 0.0)

    def test_bot_munafa_affiliate_katkar(self):
        fin, ledger = make()
        bot_payment(ledger, 100)
        fin.record_bot_affiliate_commission("pay_b1", "aff-1", 40, now=T0)
        bot = fin.daily_report(DAY)["projects"]["BOT"]["currencies"]["USD"]
        self.assertEqual(bot["kul_bikri"], 100.0)
        self.assertEqual(bot["asal_munafa"], 60.0)

    def test_refund_par_commission_ulta(self):
        fin, ledger = make()
        hub_payment(ledger, 1000)
        fin.record_hub_commission("pay_h1", "grocery", "ven-1", now=T0)
        ledger.record_refund("pay_h1", "ref_h1", 500, now=T0)
        hub = fin.daily_report(DAY)["projects"]["HUB"]["currencies"]["INR"]
        self.assertEqual(hub["hub_platform_commission"], 50.0)
        self.assertEqual(hub["vendor_hissa_payable"], 450.0)
        ledger.record_refund("pay_h1", "ref_h2", 500, now=T0)
        hub = fin.daily_report(DAY)["projects"]["HUB"]["currencies"]["INR"]
        self.assertEqual(hub["hub_platform_commission"], 0.0)
        self.assertEqual(hub["vendor_hissa_payable"], 0.0)

    def test_project_alag_kharcha_mix_nahi(self):
        fin, ledger = make()
        verified_payment(ledger, amount=99)
        hub_payment(ledger, 1000)
        fin.record_expense("exp-1", "KGF", 10, "INR", "server", now=T0)
        rep = fin.daily_report(DAY)["projects"]
        self.assertEqual(
            rep["KGF"]["currencies"]["INR"]["kharcha"], 10.0)
        self.assertEqual(
            rep["HUB"]["currencies"]["INR"]["kharcha"], 0.0)
        self.assertEqual(rep["BOT"]["currencies"], {})
        self.assertEqual(rep["BOT"]["activity_count"], 0)

    def test_zero_din_zero_report(self):
        fin, _ = make()
        rep = fin.daily_report(DAY)
        for project in ("KGF", "HUB", "BOT"):
            self.assertEqual(rep["projects"][project]["currencies"], {})
            self.assertEqual(rep["projects"][project]["activity_count"], 0)

    def test_din_alag_hisaab_alag(self):
        fin, ledger = make()
        verified_payment(ledger, amount=99, now=T0)
        kal = datetime(2026, 12, 13, 12, 0, tzinfo=IST).timestamp()
        verified_payment(ledger, amount=199, order_id="O-K2",
                         payment_id="pay_k2", now=kal)
        aaj = fin.daily_report(DAY)["projects"]["KGF"]["currencies"]["INR"]
        kal_rep = fin.daily_report("2026-12-13")["projects"]["KGF"][
            "currencies"]["INR"]
        self.assertEqual(aaj["kul_bikri"], 99.0)
        self.assertEqual(kal_rep["kul_bikri"], 199.0)
        kul = fin.project_summary("KGF")["currencies"]["INR"]
        self.assertEqual(kul["kul_bikri"], 298.0)

    def test_galat_din_error(self):
        fin, _ = make()
        self.assertIn("error", fin.daily_report("12-12-2026"))

    def test_expense_duplicate_unknown_block(self):
        fin, _ = make()
        d, _ = fin.record_expense("exp-1", "KGF", 10, "INR", "server", now=T0)
        self.assertEqual(d.status, ALLOW)
        d, _ = fin.record_expense("exp-1", "KGF", 10, "INR", "server", now=T0)
        self.assertEqual(d.status, BLOCK)
        d, _ = fin.record_expense("exp-2", "XYZ", 10, "INR", "server", now=T0)
        self.assertEqual(d.status, BLOCK)
        d, _ = fin.record_expense("exp-3", "KGF", -5, "INR", "server", now=T0)
        self.assertEqual(d.status, BLOCK)


class SettlementTest(unittest.TestCase):
    def test_matched_settlement_bank_number(self):
        fin, ledger = make()
        hub_payment(ledger, 1000)
        hub_payment(ledger, 500, "O-H2", "pay_h2")
        d, rec = fin.record_settlement("set-1", "HUB",
                                       ["pay_h1", "pay_h2"], 1500, 1470,
                                       "INR", fee_amount=30, now=T0)
        self.assertEqual(d.status, ALLOW)
        self.assertEqual(rec.status, "matched")
        hub = fin.daily_report(DAY)["projects"]["HUB"]["currencies"]["INR"]
        self.assertEqual(hub["bank_mein_aaya"], 1470.0)
        self.assertEqual(hub["kul_bikri"], 1500.0)

    def test_mismatch_review_bank_nahi_gina(self):
        fin, ledger = make()
        hub_payment(ledger, 1000)
        d, rec = fin.record_settlement("set-1", "HUB", ["pay_h1"], 900,
                                       900, "INR", now=T0)
        self.assertEqual(d.status, WAIT)
        self.assertEqual(rec.status, "review")
        hub = fin.daily_report(DAY)["projects"]["HUB"]["currencies"]["INR"]
        self.assertEqual(hub["bank_mein_aaya"], 0.0)
        self.assertEqual(hub["settlement_review_count"], 1)

    def test_recheck_sudhar_par_matched(self):
        fin, ledger = make()
        hub_payment(ledger, 1000)
        fin.record_settlement("set-1", "HUB", ["pay_h1"], 900, 900, "INR",
                              now=T0)
        d, rec = fin.recheck_settlement("set-1", gateway_amount=1000,
                                        bank_amount=980, fee_amount=20,
                                        now=T0)
        self.assertEqual(d.status, ALLOW)
        self.assertEqual(rec.status, "matched")
        hub = fin.daily_report(DAY)["projects"]["HUB"]["currencies"]["INR"]
        self.assertEqual(hub["bank_mein_aaya"], 980.0)

    def test_duplicate_settlement_block(self):
        fin, ledger = make()
        hub_payment(ledger, 1000)
        fin.record_settlement("set-1", "HUB", ["pay_h1"], 1000, 1000, "INR",
                              now=T0)
        # wahi settlement id
        d, _ = fin.record_settlement("set-1", "HUB", ["pay_h1"], 1000, 1000,
                                     "INR", now=T0)
        self.assertEqual(d.status, BLOCK)
        # nayi id, wahi payment
        d, _ = fin.record_settlement("set-2", "HUB", ["pay_h1"], 1000, 1000,
                                     "INR", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_settlement_project_mix_block(self):
        fin, ledger = make()
        hub_payment(ledger, 1000)
        verified_payment(ledger, amount=99)
        d, _ = fin.record_settlement("set-1", "HUB", ["pay_h1", "pay_k1"],
                                     1099, 1099, "INR", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_settlement_currency_mix_block(self):
        fin, ledger = make()
        bot_payment(ledger, 59)
        d, _ = fin.record_settlement("set-1", "BOT", ["pay_b1"], 59, 59,
                                     "INR", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_settlement_refund_katkar_expected(self):
        fin, ledger = make()
        hub_payment(ledger, 1000)
        ledger.record_refund("pay_h1", "ref_h1", 200, now=T0)
        d, rec = fin.record_settlement("set-1", "HUB", ["pay_h1"], 800, 800,
                                       "INR", now=T0)
        self.assertEqual(d.status, ALLOW)
        self.assertEqual(float(rec.expected_amount), 800.0)

    def test_settlement_pending_payment_block(self):
        fin, ledger = make()
        ledger.register_order("O-H1", "HUB", 1000, "INR", customer_id="c",
                              country="IN", country_source="server_record",
                              now=T0)
        ledger.record_payment("O-H1", "pay_h1", 1000, "INR", project="HUB",
                              customer_id="c", country="IN",
                              country_source="server_record", now=T0)
        d, _ = fin.record_settlement("set-1", "HUB", ["pay_h1"], 1000, 1000,
                                     "INR", now=T0)
        self.assertEqual(d.status, BLOCK)

    def test_audit_secret_nahi(self):
        fin, ledger = make()
        hub_payment(ledger)
        fin.record_hub_commission("pay_h1", "grocery", "ven-1", now=T0)
        for row in fin.audit_log():
            self.assertNotIn(SECRET, str(row))


if __name__ == "__main__":
    unittest.main()

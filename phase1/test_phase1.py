import unittest
from decimal import Decimal
from sandbox_broker import (SandboxBroker, Disconnected, DuplicateOrder,
                            RiskBlocked, SandboxError)
from affiliate import AffiliateTracker

class SandboxTests(unittest.TestCase):
    def setUp(self): self.b = SandboxBroker(capital=10000)
    def test_place_ok(self):
        o = self.b.place("o1", "XAUUSD", "BUY", 1, 100, 97)
        self.assertEqual(o.status, "OPEN"); self.assertEqual(o.mode, "SANDBOX")
    def test_modify_stop_loss(self):
        self.b.place("o1", "XAUUSD", "BUY", 1, 100, 97)
        self.assertEqual(self.b.modify("o1", new_stop_loss=98).stop_loss, 98)
    def test_modify_invalid_sl_blocked(self):
        self.b.place("o1", "XAUUSD", "BUY", 1, 100, 97)
        with self.assertRaises(RiskBlocked): self.b.modify("o1", new_stop_loss=101)
    def test_cancel_and_idempotent(self):
        self.b.place("o1", "XAUUSD", "BUY", 1, 100, 97)
        self.assertEqual(self.b.cancel("o1").status, "CANCELLED")
        self.assertEqual(self.b.cancel("o1").status, "CANCELLED")
    def test_duplicate_blocked(self):
        self.b.place("o1", "XAUUSD", "BUY", 1, 100, 97)
        with self.assertRaises(DuplicateOrder):
            self.b.place("o1", "XAUUSD", "BUY", 1, 100, 97)
    def test_missing_or_wrong_stop_loss_blocked(self):
        with self.assertRaises(RiskBlocked): self.b.place("o1", "X", "BUY", 1, 100, 100)
        with self.assertRaises(RiskBlocked): self.b.place("o2", "X", "SELL", 1, 100, 99)
    def test_per_trade_risk_blocked(self):  # risk 500 > 4% of 10000=400
        with self.assertRaises(RiskBlocked): self.b.place("o1", "X", "BUY", 10, 100, 50)
    def test_max_exposure_blocked(self):  # 30*100=3000 > 25% cap, risk chhota rakha
        with self.assertRaises(RiskBlocked): self.b.place("o1", "X", "BUY", 30, 100, 99)
    def test_daily_loss_limit_blocks_new(self):
        self.b.record_loss(800)  # 8% of 10000
        with self.assertRaises(RiskBlocked): self.b.place("o1", "X", "BUY", 1, 100, 99)
    def test_kill_switch_closes_and_blocks(self):
        self.b.place("o1", "X", "BUY", 1, 100, 99)
        self.assertEqual(self.b.activate_kill_switch(), ["o1"])
        self.assertEqual(self.b.orders["o1"].status, "CLOSED")
        with self.assertRaises(RiskBlocked): self.b.place("o2", "X", "BUY", 1, 100, 99)
    def test_disconnect_blocks_place_modify_cancel(self):
        self.b.place("o1", "X", "BUY", 1, 100, 99)
        self.b.connected = False
        with self.assertRaises(Disconnected): self.b.place("o2", "X", "BUY", 1, 100, 99)
        with self.assertRaises(Disconnected): self.b.modify("o1", new_stop_loss=98)
        with self.assertRaises(Disconnected): self.b.cancel("o1")
        self.b.connected = True  # reconnect par cancel chalega
        self.assertEqual(self.b.cancel("o1").status, "CANCELLED")
    def test_withdrawal_always_off(self):
        self.assertFalse(self.b.withdrawal_permission)
        with self.assertRaises(RiskBlocked): self.b.withdraw(100)
    def test_failed_order_unknown_cancel(self):
        with self.assertRaises(SandboxError): self.b.cancel("nope")

class AffiliateTests(unittest.TestCase):
    def setUp(self):
        self.t = AffiliateTracker()
        self.p = self.t.register("partner-kenya-1", "KE")
    def test_unique_referral_link(self):
        self.assertTrue(self.p.referral_code.startswith("KOB-"))
        self.assertIn(self.p.referral_code, self.t.referral_link(self.p.referral_code))
        q = self.t.register("partner-kenya-2", "KE")
        self.assertNotEqual(self.p.referral_code, q.referral_code)
    def test_india_partner_blocked(self):
        with self.assertRaises(ValueError): self.t.register("p-in", "IN")
    def test_click_enquiry_zero_commission(self):
        self.assertEqual(self.t.record_click_or_enquiry(self.p.referral_code, "click"), Decimal("0.00"))
        self.assertEqual(self.p.balance, Decimal("0.00"))
    def test_unconfirmed_or_unsettled_zero(self):
        self.assertEqual(self.t.record_payment(self.p.referral_code, "pay1", 100, True, False, "KE"), Decimal("0.00"))
        self.assertEqual(self.t.record_payment(self.p.referral_code, "pay2", 100, False, True, "KE"), Decimal("0.00"))
    def test_confirmed_settled_40pct(self):
        self.assertEqual(self.t.record_payment(self.p.referral_code, "pay3", 100, True, True, "KE"), Decimal("40.00"))
        self.assertEqual(self.p.balance, Decimal("40.00"))
    def test_duplicate_payment_no_double(self):
        self.t.record_payment(self.p.referral_code, "pay4", 50, True, True, "KE")
        self.t.record_payment(self.p.referral_code, "pay4", 50, True, True, "KE")
        self.assertEqual(self.p.balance, Decimal("20.00"))
    def test_refund_adjustment(self):
        self.t.record_payment(self.p.referral_code, "pay5", 100, True, True, "KE")
        self.assertEqual(self.t.record_refund("pay5", 100), Decimal("-40.00"))
        self.assertEqual(self.p.balance, Decimal("0.00"))
        self.assertEqual(self.t.record_refund("pay5", 100), Decimal("0.00"))  # duplicate safe
    def test_india_payment_blocked(self):
        with self.assertRaises(ValueError):
            self.t.record_payment(self.p.referral_code, "pay6", 100, True, True, "IN")

if __name__ == "__main__":
    unittest.main(verbosity=2)

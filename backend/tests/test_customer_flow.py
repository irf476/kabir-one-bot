"""Customer flow tests — registration se sandbox demo trade tak."""
import unittest

from kabir_one_bot.customer_flow import CustomerFlow, FlowError


class TestCustomerFlow(unittest.TestCase):
    def setUp(self):
        self.flow = CustomerFlow()

    def _kenya(self):
        return self.flow.register(
            name="TEST Customer", email="test@example.invalid",
            password="test-password-123", country="KE",
            broker="Sandbox Broker", consent=True, is_test=True)

    def test_india_registration_blocked(self):
        with self.assertRaises(FlowError):
            self.flow.register(name="X", email="x@example.invalid",
                               password="password-123", country="IN",
                               broker="Any")

    def test_kenya_registration_waitlist_pending(self):
        out = self._kenya()
        self.assertEqual(out["country_status"], "PENDING")
        self.assertEqual(out["waitlist_status"],
                         "WAITLIST_PENDING_APPROVAL")
        self.assertFalse(out["live_trading"])

    def test_login_sahi_aur_galat(self):
        self._kenya()
        ok = self.flow.login(email="test@example.invalid",
                             password="test-password-123")
        self.assertEqual(ok["country"], "KE")
        with self.assertRaises(FlowError):
            self.flow.login(email="test@example.invalid",
                            password="galat-password")

    def test_waitlist_test_entry_label(self):
        self._kenya()
        self.assertEqual(len(self.flow.waitlist()), 0)  # asal customer 0
        rows = self.flow.waitlist(include_test=True)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["is_test"], 1)
        self.assertEqual(rows[0]["broker"], "Sandbox Broker")

    def test_withdrawal_scope_reject(self):
        cid = self._kenya()["customer_id"]
        with self.assertRaises(FlowError):
            self.flow.connect_broker(cid, broker="Sandbox Broker",
                                     scopes=("trade", "withdraw"))

    def test_connect_sandbox_live_gate_band(self):
        cid = self._kenya()["customer_id"]
        out = self.flow.connect_broker(cid, broker="Sandbox Broker")
        self.assertEqual(out["mode"], "sandbox")
        self.assertFalse(out["live_gate_open"])
        self.assertTrue(out["live_gate_reasons"])

    def test_dashboard_risk_7_target_4(self):
        cid = self._kenya()["customer_id"]
        self.flow.connect_broker(cid, broker="Sandbox Broker")
        state = self.flow.dashboard_state(cid)
        self.assertEqual(state["risk_config"]["risk_pct"], 7.0)
        self.assertEqual(state["risk_config"]["profit_target_pct"], 4.0)
        self.assertFalse(state["live_gate"]["open"])

    def test_demo_trade_poora_flow(self):
        cid = self._kenya()["customer_id"]
        self.flow.connect_broker(cid, broker="Sandbox Broker")
        out = self.flow.demo_trade(cid)
        self.assertEqual(out["order_status"], "FILLED")
        self.assertEqual(out["exit_status"], ["CLOSED"])
        self.assertEqual(out["positions_open"], 0)
        self.assertGreater(out["balance_after"], out["balance_before"])
        self.assertTrue(out["history"])
        self.assertFalse(out["live_order"])

    def test_consent_bina_auto_band(self):
        out = self.flow.register(
            name="TEST NoConsent", email="nc@example.invalid",
            password="test-password-123", country="KE",
            broker="Sandbox Broker", consent=False, is_test=True)
        cid = out["customer_id"]
        self.flow.connect_broker(cid, broker="Sandbox Broker")
        with self.assertRaises(Exception):
            self.flow.dashboard(cid).customer_action("auto_on")

    def test_kill_switch_dashboard_se(self):
        cid = self._kenya()["customer_id"]
        self.flow.connect_broker(cid, broker="Sandbox Broker")
        state = self.flow.dashboard(cid).customer_action("kill")
        self.assertTrue(state["kill_switch"])
        self.assertFalse(state["auto_on"])

    def test_flow_html_sach_saaf(self):
        cid = self._kenya()["customer_id"]
        self.flow.connect_broker(cid, broker="Sandbox Broker")
        page = self.flow.render_flow_html(cid)
        for shabd in ("India BLOCKED", "PENDING", "Withdrawal",
                      "Kill Switch", "7%", "4%", "live trading"):
            self.assertIn(shabd, page)


if __name__ == "__main__":
    unittest.main()

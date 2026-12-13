import json
import threading
import unittest
import urllib.request

from kabir_one_bot import (ApprovalRecord, CountryRegistry, LiveBrokerAdapter,
                           LiveGate, OrderRequest, OrderStatus, RiskConfig,
                           SandboxAdapter, Side, Signal, TradingEngine)
from kabir_one_bot.broker import BrokerError, LiveGateRejected
from kabir_one_bot.dashboard import DashboardService, serve
from kabir_one_bot.risk import RiskEngine
from kabir_one_bot.store import Store, Vault, hash_password, verify_password


def make_engine(country="KE", balance=100_000, consent=True, auto=True):
    adapter = SandboxAdapter(balance=balance)
    adapter.set_price("XAUUSD", 2000.0)
    adapter.connect("vault:test:broker")
    engine = TradingEngine(customer_id="c1", country=country,
                           adapter=adapter, consent=consent)
    if auto:
        engine.set_auto(True)
    return engine, adapter


class TestCountryGate(unittest.TestCase):
    def test_india_engine_blocked(self):
        with self.assertRaises(BrokerError):
            make_engine(country="IN")

    def test_india_registration_blocked(self):
        store = Store()
        with self.assertRaises(ValueError):
            store.register_customer("x", "x@y.z", "pw", "IN")

    def test_kenya_pending_live_gate_closed(self):
        ok, reasons = LiveGate().check("KE")
        self.assertFalse(ok)
        self.assertTrue(any("PENDING" in r for r in reasons))

    def test_unknown_country_off(self):
        ok, _ = LiveGate().check("ZZ")
        self.assertFalse(ok)

    def test_india_cannot_be_verified(self):
        reg = CountryRegistry()
        rec = ApprovalRecord("IN", "r", "p", "b", "l", "w", "k", "pay",
                             "ad", "legal")
        with self.assertRaises(ValueError):
            reg.set_verified(rec)

    def test_incomplete_approval_rejected(self):
        reg = CountryRegistry()
        with self.assertRaises(ValueError):
            reg.set_verified(ApprovalRecord("KE", regulator="CMA"))

    def test_live_adapter_rejects_without_all_three(self):
        inner = SandboxAdapter()
        inner.set_price("XAUUSD", 2000)
        gate = LiveGate()  # KE pending, no permission, no owner approval
        live = LiveBrokerAdapter(inner, gate, "KE")
        with self.assertRaises(LiveGateRejected):
            live.place_order(OrderRequest("id1", "XAUUSD", Side.BUY, 1,
                                          stop_loss=1960))

    def test_live_adapter_rejects_india_even_with_flags(self):
        inner = SandboxAdapter()
        inner.set_price("XAUUSD", 2000)
        gate = LiveGate(broker_written_permission=True,
                        owner_live_approval=True)
        live = LiveBrokerAdapter(inner, gate, "IN")
        with self.assertRaises(LiveGateRejected):
            live.place_order(OrderRequest("id1", "XAUUSD", Side.BUY, 1,
                                          stop_loss=1960))

    def test_live_gate_opens_only_with_all_three(self):
        reg = CountryRegistry()
        reg.set_verified(ApprovalRecord(
            "KE", "CMA", "prod-ref", "BrokerX", "lic-ref",
            "written-api-ref", "kyc-ref", "pay-ref", "ad-ref", "legal-ref"))
        gate = LiveGate(registry=reg, broker_written_permission=True,
                        owner_live_approval=True)
        ok, reasons = gate.check("KE")
        self.assertTrue(ok, reasons)
        # ek bhi lock band = gate band
        gate.owner_live_approval = False
        self.assertFalse(gate.check("KE")[0])


class TestRiskEngine(unittest.TestCase):
    def test_defaults_7_risk_4_target(self):
        cfg = RiskConfig()
        self.assertEqual((cfg.risk_pct, cfg.profit_target_pct), (7.0, 4.0))

    def test_sizing_risk_not_exposure(self):
        # balance 100k, entry 2000, SL 1960 (40 door)
        # risk budget 7000 -> qty 175; exposure cap 25k -> qty 12.5
        # quantity exposure se bandhegi, risk asal mein 500 hoga
        r = RiskEngine().size_position(balance=100_000, entry=2000,
                                       side=Side.BUY, stop_loss=1960)
        self.assertTrue(r.allowed)
        self.assertAlmostEqual(r.quantity, 12.5)
        self.assertAlmostEqual(r.exposure_amount, 25_000)
        self.assertLessEqual(r.risk_amount, 7_000)

    def test_sizing_tight_sl_risk_binds(self):
        # SL 1990 (10 door): qty_by_risk=700, exposure qty=12.5 -> 12.5
        # bade balance par risk bandhe: balance 10 lakh, cap 2.5 lakh
        r = RiskEngine().size_position(balance=1_000_000, entry=2000,
                                       side=Side.BUY, stop_loss=1900)
        # risk 70k/100=700 qty; exposure 250k/2000=125 qty -> 125
        self.assertAlmostEqual(r.quantity, 125)
        self.assertLessEqual(r.risk_amount, 70_000)

    def test_profit_target_price(self):
        r = RiskEngine().size_position(balance=100_000, entry=2000,
                                       side=Side.BUY, stop_loss=1960)
        # target 4000 / qty 12.5 = 320 -> TP 2320
        self.assertAlmostEqual(r.take_profit_price, 2320)

    def test_old_model_configurable(self):
        cfg = RiskConfig(risk_pct=4.0, profit_target_pct=7.0)
        r = RiskEngine(cfg).size_position(balance=100_000, entry=2000,
                                          side=Side.BUY, stop_loss=1960)
        self.assertTrue(r.allowed)
        self.assertAlmostEqual(r.take_profit_price, 2000 + 7000 / 12.5)

    def test_sl_direction_and_missing(self):
        eng = RiskEngine()
        self.assertFalse(eng.size_position(
            balance=100_000, entry=2000, side=Side.BUY,
            stop_loss=2010).allowed)
        self.assertFalse(eng.size_position(
            balance=100_000, entry=2000, side=Side.BUY,
            stop_loss=None).allowed)

    def test_daily_loss_halt(self):
        eng = RiskEngine()
        eng.note_balance(100_000)
        reasons = eng.halt_reasons(91_000)  # 9% gira > 8% band
        self.assertTrue(any("Daily loss" in r for r in reasons))

    def test_drawdown_halt(self):
        eng = RiskEngine(RiskConfig(max_daily_loss_pct=50))
        eng.note_balance(100_000)
        eng.day_start_balance = 80_000
        reasons = eng.halt_reasons(79_000)  # peak se 21% neeche
        self.assertTrue(any("drawdown" in r for r in reasons))

    def test_exposure_cap_full_blocks(self):
        r = RiskEngine().size_position(balance=100_000, entry=2000,
                                       side=Side.BUY, stop_loss=1960,
                                       open_exposure=25_000)
        self.assertFalse(r.allowed)


class TestEngine(unittest.TestCase):
    def test_signal_to_fill_and_sl_exit(self):
        engine, adapter = make_engine()
        res = engine.process_signal(Signal("XAUUSD", Side.BUY,
                                           stop_loss=1960))
        self.assertEqual(res.status, OrderStatus.FILLED)
        self.assertEqual(len(adapter.positions()), 1)
        adapter.set_price("XAUUSD", 1955)
        exits = engine.on_tick("XAUUSD", 1955)
        self.assertEqual(exits[0].status, OrderStatus.CLOSED)
        self.assertEqual(len(adapter.positions()), 0)
        self.assertLess(adapter.account_balance(), 100_000)

    def test_tp_auto_exit_profit(self):
        engine, adapter = make_engine()
        engine.process_signal(Signal("XAUUSD", Side.BUY, stop_loss=1960,
                                     take_profit=2100))
        adapter.set_price("XAUUSD", 2105)
        exits = engine.on_tick("XAUUSD", 2105)
        self.assertEqual(exits[0].status, OrderStatus.CLOSED)
        self.assertGreater(adapter.account_balance(), 100_000)

    def test_duplicate_signal_blocked(self):
        engine, adapter = make_engine()
        sig = Signal("XAUUSD", Side.BUY, stop_loss=1960,
                     client_order_id="dup-1")
        self.assertEqual(engine.process_signal(sig).status,
                         OrderStatus.FILLED)
        self.assertEqual(engine.process_signal(sig).status,
                         OrderStatus.REJECTED)
        self.assertEqual(len(adapter.positions()), 1)

    def test_auto_off_and_no_consent_block(self):
        engine, _ = make_engine(auto=False)
        self.assertEqual(engine.process_signal(
            Signal("XAUUSD", Side.BUY, 1960)).status, OrderStatus.REJECTED)
        engine2, _ = make_engine(consent=False, auto=False)
        with self.assertRaises(BrokerError):
            engine2.set_auto(True)

    def test_customer_stop_and_kill_switch(self):
        engine, adapter = make_engine()
        engine.process_signal(Signal("XAUUSD", Side.BUY, 1960))
        closed = engine.engage_kill_switch()
        self.assertEqual(closed, ["XAUUSD"])
        self.assertEqual(len(adapter.positions()), 0)
        self.assertEqual(engine.process_signal(
            Signal("XAUUSD", Side.BUY, 1960)).status, OrderStatus.REJECTED)

    def test_disconnect_unknown_no_resend(self):
        engine, adapter = make_engine()
        adapter.disconnect()
        res = engine.process_signal(Signal("XAUUSD", Side.BUY, 1960,
                                           client_order_id="dc-1"))
        self.assertEqual(res.status, OrderStatus.UNKNOWN)
        adapter.reconnect()
        # wahi id dobara = duplicate reject, naya order nahi
        self.assertEqual(engine.process_signal(
            Signal("XAUUSD", Side.BUY, 1960,
                   client_order_id="dc-1")).status, OrderStatus.REJECTED)
        self.assertEqual(len(adapter.positions()), 0)

    def test_modify_and_cancel_limit(self):
        engine, adapter = make_engine()
        res = adapter.place_order(OrderRequest(
            "lim-1", "XAUUSD", Side.BUY, 1, order_type="LIMIT",
            limit_price=1900, stop_loss=1860))
        self.assertEqual(res.status, OrderStatus.ACCEPTED)
        mod = engine.modify(res.broker_order_id, stop_loss=1850)
        self.assertEqual(mod.broker_order_id, res.broker_order_id)
        can = engine.cancel(res.broker_order_id)
        self.assertEqual(can.status, OrderStatus.CANCELLED)

    def test_withdrawal_scope_rejected(self):
        adapter = SandboxAdapter()
        with self.assertRaises(BrokerError):
            adapter.connect("vault:x", scopes=("trade", "withdraw"))
        self.assertFalse(hasattr(adapter, "withdraw"))

    def test_adapter_idempotency(self):
        adapter = SandboxAdapter()
        adapter.set_price("XAUUSD", 2000)
        req = OrderRequest("same", "XAUUSD", Side.BUY, 1, stop_loss=1960)
        a = adapter.place_order(req)
        b = adapter.place_order(req)
        self.assertEqual(a.broker_order_id, b.broker_order_id)
        self.assertEqual(len(adapter.positions()), 1)


class TestStoreDashboard(unittest.TestCase):
    def test_password_hash(self):
        stored = hash_password("sahi-password")
        self.assertTrue(verify_password("sahi-password", stored))
        self.assertFalse(verify_password("galat", stored))
        self.assertNotIn("sahi-password", stored)

    def test_vault_fail_closed_and_no_plaintext(self):
        store = Store()
        with self.assertRaises(RuntimeError):
            store.vault.store("c1", "brokerx", b"super-secret-key")
        store.vault = Vault(store.db,
                            encryptor=lambda s: (bytes(b ^ 0x5A for b in s),
                                                 "kms-key-1"))
        ref = store.vault.store("c1", "brokerx", b"super-secret-key")
        row = store.db.execute(
            "SELECT credential_ciphertext FROM broker_connections"
        ).fetchone()
        self.assertNotIn(b"super-secret-key", row[0])
        self.assertTrue(ref.startswith("vault:"))
        with self.assertRaises(ValueError):
            store.vault.store("c1", "brokerx", b"x",
                              scopes=("withdraw",))

    def test_dashboard_http_roundtrip(self):
        engine, _ = make_engine()
        service = DashboardService(engine, LiveGate())
        server = serve(service, port=0)
        port = server.server_address[1]
        t = threading.Thread(target=server.serve_forever, daemon=True)
        t.start()
        try:
            with urllib.request.urlopen(
                    f"http://127.0.0.1:{port}/api/state") as r:
                state = json.loads(r.read())
            self.assertEqual(state["country_status"], "PENDING")
            self.assertFalse(state["live_gate"]["open"])
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/admin/risk",
                data=json.dumps({"risk_pct": 4.0,
                                 "profit_target_pct": 7.0}).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as r:
                state = json.loads(r.read())
            self.assertEqual(state["risk_config"]["risk_pct"], 4.0)
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/") as r:
                self.assertIn("Kabir One Bot", r.read().decode())
        finally:
            server.shutdown()


if __name__ == "__main__":
    unittest.main()

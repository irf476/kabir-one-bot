"""Auto Engine v1 test — paper lifecycle, taale, sizing. Bina network."""
import os
import sys
import time
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from integrations.auto_engine import (AutoEngine, PaperAdapter, Signal,
                                      make_paper_engine, size_position)
from integrations.adapters.base import LiveLockedError
from integrations.adapters.ctrader_demo import CTraderDemoAdapter
from integrations.market_data import MarketSnapshot


def sig(instrument, direction, price, **kw):
    """Fresh verified paper snapshot ke saath signal (14va module:
    snapshot bina order BLOCK hai, isiliye lawful raasta yahi hai)."""
    kw.setdefault("market_snapshot", MarketSnapshot(
        instrument, price, time.time(), "paper_simulation", True))
    return Signal(instrument, direction, price, **kw)


def ready_engine(capital=1000000.0, choice=15.0):
    eng = make_paper_engine(capital=capital, capital_choice_pct=choice)
    eng.grant_consent("v1")
    eng.set_auto(True)
    return eng


class TestSizing(unittest.TestCase):
    def test_risk_4_objective_7_on_10_lakh(self):
        s = size_position(1000000.0, Signal("XAU_USD", "UP", 2650.0))
        self.assertAlmostEqual(s["risk_limit"], 40000.0)
        self.assertAlmostEqual(s["objective_limit"], 70000.0)
        self.assertAlmostEqual(s["notional"], 150000.0)  # 15% capital

    def test_sl_distance_limits_quantity(self):
        # SL doori badi ho to quantity risk se seemit hogi
        s = size_position(1000000.0, Signal("BTCUSDT", "UP", 100000.0,
                                            risk_level=90000.0,
                                            product="crypto_spot"))
        self.assertLessEqual(s["risk_amount"], 40000.0 + 1e-6)
        self.assertLessEqual(s["notional"], 150000.0 + 1e-6)


class TestPaperLifecycle(unittest.TestCase):
    def test_target_hit_full_cycle(self):
        eng = ready_engine()
        r = eng.on_signal(sig("XAU_USD", "UP", 2650.0))
        self.assertEqual(r["status"], "FILLED_PAPER")
        self.assertEqual(len(eng.positions), 1)
        pos = eng.positions[0]
        self.assertAlmostEqual(pos.risk_amount, 40000.0, delta=1.0)
        closed = eng.on_price("XAU_USD", pos.objective_price + 1)
        self.assertEqual(len(closed), 1)
        self.assertEqual(closed[0]["status"], "TARGET_HIT")
        self.assertGreater(closed[0]["pnl"], 0)
        self.assertEqual(eng.pnl_summary()["closed_trades"], 1)

    def test_sl_hit_loss_within_risk(self):
        eng = ready_engine()
        eng.on_signal(sig("XAU_USD", "UP", 2650.0))
        pos = eng.positions[0]
        closed = eng.on_price("XAU_USD", pos.stop_loss_price - 1)
        self.assertEqual(closed[0]["status"], "SL_HIT")
        self.assertAlmostEqual(closed[0]["pnl"], -40000.0, delta=1.0)

    def test_down_direction(self):
        eng = ready_engine()
        eng.on_signal(sig("EUR_USD", "DOWN", 1.10))
        pos = eng.positions[0]
        self.assertLess(pos.objective_price, pos.entry_price)
        self.assertGreater(pos.stop_loss_price, pos.entry_price)
        closed = eng.on_price("EUR_USD", pos.objective_price - 0.001)
        self.assertEqual(closed[0]["status"], "TARGET_HIT")

    def test_wait_no_order(self):
        eng = ready_engine()
        r = eng.on_signal(sig("XAU_USD", "WAIT", 2650.0))
        self.assertEqual(r["status"], "WAIT")
        self.assertEqual(len(eng.positions), 0)

    def test_auto_off_blocks(self):
        eng = make_paper_engine()
        eng.grant_consent("v1")   # ON nahi kiya
        r = eng.on_signal(sig("XAU_USD", "UP", 2650.0))
        self.assertEqual(r["status"], "BLOCK")
        self.assertFalse(r["adapter_called"])

    def test_no_consent_blocks(self):
        eng = make_paper_engine()
        eng.set_auto(True)        # consent nahi diya
        r = eng.on_signal(sig("XAU_USD", "UP", 2650.0))
        self.assertNotEqual(r["status"], "FILLED_PAPER")
        self.assertEqual(len(eng.positions), 0)

    def test_kill_switch_closes_and_blocks(self):
        eng = ready_engine()
        eng.on_signal(sig("XAU_USD", "UP", 2650.0))
        out = eng.emergency_stop("test")
        self.assertEqual(len(out["closed_positions"]), 1)
        self.assertEqual(len(eng.positions), 0)
        eng.set_auto(True)
        r = eng.on_signal(sig("XAU_USD", "UP", 2650.0))
        self.assertNotEqual(r["status"], "FILLED_PAPER")

    def test_manual_off(self):
        eng = ready_engine()
        r = eng.on_signal(sig("XAU_USD", "UP", 2650.0))
        oid = r["position"]["order_id"]
        closed = eng.manual_off(oid, 2660.0)
        self.assertEqual(closed["status"], "MANUAL_OFF")
        self.assertEqual(len(eng.order_history()), 1)

    def test_exposure_cap_blocks_second_big(self):
        eng = ready_engine(choice=25.0)
        eng.on_signal(sig("XAU_USD", "UP", 2650.0))   # 25% exposure
        r = eng.on_signal(sig("EUR_USD", "UP", 1.10))
        self.assertNotEqual(r["status"], "FILLED_PAPER")  # 25% cap block


class TestModeLocks(unittest.TestCase):
    def test_live_mode_locked(self):
        with self.assertRaises(LiveLockedError):
            AutoEngine("c1", "oanda", "live", "KE", 100000.0, PaperAdapter())

    def test_india_demo_locked(self):
        with self.assertRaises(LiveLockedError):
            AutoEngine("c1", "oanda", "demo", "IN", 100000.0, PaperAdapter())

    def test_india_paper_allowed(self):
        eng = make_paper_engine(country="IN")
        self.assertEqual(eng.mode, "paper")

    def test_ctrader_skeleton_no_fake_sent(self):
        ad = CTraderDemoAdapter()
        ad.enable_demo()
        from integrations.core import OrderIntent
        intent = OrderIntent("c1", "ctrader", "EURUSD", "UP", 0.1,
                             10000.0, 400.0, stop_loss_price=1.09,
                             objective_price=1.12, mode="demo", country="KE")
        r = ad.place_order(intent)
        self.assertEqual(r["status"], "DISABLED")
        self.assertFalse(r["network_call"])
        payload = CTraderDemoAdapter.build_order_payload(intent)
        self.assertEqual(payload["tradeSide"], "BUY")


if __name__ == "__main__":
    unittest.main(verbosity=2)

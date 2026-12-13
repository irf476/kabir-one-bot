"""Risk Engine (14va module) test — bina network/secret/asal order."""
import math
import os
import sys
import time
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from integrations.auto_engine import (AutoEngine, PaperAdapter, Signal,
                                      make_paper_engine, size_position)
from integrations.backend import Backend
from integrations.core import (AccountState, ConsentGate, GeoBlock,
                               KillSwitch, OrderIntent, OrderLog,
                               OrderPipeline, RiskGuard)
from integrations.country_access import CountryAccessGate
from integrations.market_data import MarketSnapshot, check_market_snapshot
from integrations.risk_engine import RiskEngine, verify_close_result

NOW = 1_800_000_000.0


def snap(instrument="XAU_USD", price=2650.0, age=0.0, **kw):
    kw.setdefault("source", "paper_simulation")
    kw.setdefault("verified", True)
    return MarketSnapshot(instrument, price, NOW - age, **kw)


def intent(**over):
    base = dict(customer_id="c1", broker="paper", instrument="XAU_USD",
                direction="UP", quantity=10.0, notional=1500.0,
                risk_amount=400.0, stop_loss_price=2610.0,
                objective_price=2720.0, product="forex", mode="paper",
                country="KE", entry_price=2650.0, objective_amount=700.0,
                client_order_id="ord-1")
    base.update(over)
    return OrderIntent(**base)


def account(**over):
    base = dict(balance=10000.0, open_exposure=0.0, day_pnl=0.0,
                trades_today=0)
    base.update(over)
    return AccountState(**base)


def ready_engine(**kw):
    eng = make_paper_engine(country="KE", **kw)
    eng.grant_consent("v1")
    eng.set_auto(True)
    return eng


def sig(instrument="XAU_USD", direction="UP", price=2650.0, **kw):
    kw.setdefault("market_snapshot", MarketSnapshot(
        instrument, price, time.time(), "paper_simulation", True))
    return Signal(instrument, direction, price, **kw)


class TestRiskGuardHardening(unittest.TestCase):
    def test_exact_limits_allow(self):
        # risk 400 = 4%, objective 700 = 7%, capital 1500 = 15%
        self.assertTrue(RiskGuard().check(intent(), account()).allowed)

    def test_risk_above_4_block(self):
        d = RiskGuard().check(intent(risk_amount=401.0,
                                     stop_loss_price=2609.9), account())
        self.assertEqual(d.status, "BLOCK")

    def test_objective_above_7_block(self):
        d = RiskGuard().check(intent(objective_price=2720.1,
                                     objective_amount=701.0), account())
        self.assertEqual(d.status, "BLOCK")

    def test_objective_missing_block(self):
        d = RiskGuard().check(intent(objective_price=None), account())
        self.assertEqual(d.status, "BLOCK")

    def test_stop_loss_wrong_side_block(self):
        d = RiskGuard().check(intent(stop_loss_price=2700.0), account())
        self.assertEqual(d.status, "BLOCK")

    def test_objective_wrong_side_block(self):
        d = RiskGuard().check(intent(objective_price=2600.0), account())
        self.assertEqual(d.status, "BLOCK")

    def test_understated_risk_block(self):
        # Kagaz par risk 10, asal SL risk 400 — jhooth pakda jayega.
        d = RiskGuard().check(intent(risk_amount=10.0), account())
        self.assertEqual(d.status, "BLOCK")

    def test_nan_inf_block(self):
        for bad in (math.nan, math.inf, -math.inf):
            self.assertEqual(RiskGuard().check(
                intent(quantity=bad), account()).status, "BLOCK")
            self.assertEqual(RiskGuard().check(
                intent(notional=bad), account()).status, "BLOCK")
            self.assertEqual(RiskGuard().check(
                intent(), account(balance=bad)).status, "BLOCK")

    def test_capital_25_allow_above_block(self):
        guard = RiskGuard(capital_choice_pct=25.0)
        self.assertTrue(guard.check(intent(notional=2500.0),
                                    account()).allowed)
        self.assertEqual(guard.check(intent(notional=2501.0),
                                     account()).status, "BLOCK")

    def test_exposure_cap_25_block(self):
        guard = RiskGuard(capital_choice_pct=25.0)
        d = guard.check(intent(notional=1000.0),
                        account(open_exposure=1501.0))
        self.assertEqual(d.status, "BLOCK")

    def test_daily_loss_stop_exact(self):
        d = RiskGuard().check(intent(), account(day_pnl=-800.0))
        self.assertEqual(d.status, "BLOCK")
        self.assertTrue(RiskGuard().check(
            intent(), account(day_pnl=-799.0)).allowed)

    def test_constructor_limits_locked(self):
        for kw in (dict(risk_per_trade_pct=4.1), dict(objective_pct=7.1),
                   dict(max_exposure_pct=25.1),
                   dict(max_daily_loss_pct=8.1),
                   dict(capital_choice_pct=20.0)):
            with self.assertRaises(ValueError, msg=str(kw)):
                RiskGuard(**kw)

    def test_lot_tick_mismatch_block(self):
        self.assertEqual(RiskGuard().check(
            intent(quantity=10.5, lot_size=1.0), account()).status, "BLOCK")
        self.assertEqual(RiskGuard().check(
            intent(stop_loss_price=2610.05, tick_size=0.1),
            account()).status, "BLOCK")


class TestMarketSnapshot(unittest.TestCase):
    def test_fresh_verified_allow(self):
        self.assertTrue(snap().validate("XAU_USD", now=NOW).allowed)

    def test_missing_snapshot_block(self):
        self.assertEqual(check_market_snapshot(None).status, "BLOCK")

    def test_stale_block(self):
        d = snap(age=60).validate("XAU_USD", now=NOW)
        self.assertEqual(d.status, "BLOCK")

    def test_future_block(self):
        d = snap(age=-60).validate("XAU_USD", now=NOW)
        self.assertEqual(d.status, "BLOCK")

    def test_unverified_and_no_source_block(self):
        self.assertEqual(snap(verified=False).validate(
            "XAU_USD", now=NOW).status, "BLOCK")
        self.assertEqual(snap(source="").validate(
            "XAU_USD", now=NOW).status, "BLOCK")

    def test_wrong_instrument_contract_block(self):
        self.assertEqual(snap().validate("EUR_USD", now=NOW).status,
                         "BLOCK")
        self.assertEqual(snap(contract_id="AAA").validate(
            "XAU_USD", now=NOW, expected_contract_id="BBB").status, "BLOCK")
        self.assertTrue(snap(contract_id="AAA").validate(
            "XAU_USD", now=NOW, expected_contract_id="AAA").allowed)

    def test_expired_contract_block(self):
        d = snap(expiry="2020-01-01").validate("XAU_USD", now=NOW)
        self.assertEqual(d.status, "BLOCK")

    def test_lot_tick_block(self):
        self.assertEqual(snap(lot_size=3.0).validate(
            "XAU_USD", now=NOW, quantity=10.0).status, "BLOCK")
        self.assertEqual(snap(tick_size=0.1).validate(
            "XAU_USD", now=NOW, prices=(2650.05,)).status, "BLOCK")


class TestEngineRiskPath(unittest.TestCase):
    def test_missing_snapshot_block_no_adapter_order(self):
        eng = ready_engine()
        r = eng.on_signal(Signal("XAU_USD", "UP", 2650.0))
        self.assertEqual(r["status"], "BLOCK")
        self.assertFalse(r["adapter_called"])
        self.assertEqual(eng.adapter.orders, {})

    def test_stale_snapshot_block(self):
        eng = ready_engine()
        stale = MarketSnapshot("XAU_USD", 2650.0, time.time() - 3600,
                               "paper_simulation", True)
        r = eng.on_signal(sig(market_snapshot=stale))
        self.assertEqual(r["status"], "BLOCK")
        self.assertEqual(eng.adapter.orders, {})

    def test_fresh_snapshot_fills_paper(self):
        eng = ready_engine()
        r = eng.on_signal(sig(client_order_id="fresh-1"))
        self.assertEqual(r["status"], "FILLED_PAPER")
        self.assertEqual(len(eng.positions), 1)

    def test_duplicate_client_order_id_block(self):
        eng = ready_engine()
        r1 = eng.on_signal(sig(client_order_id="dup-1"))
        self.assertEqual(r1["status"], "FILLED_PAPER")
        r2 = eng.on_signal(sig(client_order_id="dup-1"))
        self.assertEqual(r2["status"], "BLOCK")
        self.assertFalse(r2["adapter_called"])
        self.assertEqual(len(eng.adapter.orders), 1)

    def test_auto_off_and_consent_revoke_block(self):
        eng = ready_engine()
        eng.set_auto(False)
        self.assertEqual(eng.on_signal(sig())["status"], "BLOCK")
        eng.set_auto(True)
        eng.revoke_consent()
        eng.set_auto(True)  # ON karne par bhi consent bina band
        r = eng.on_signal(sig())
        self.assertEqual(r["status"], "BLOCK")
        self.assertEqual(eng.adapter.orders, {})

    def test_daily_loss_stop_engine(self):
        eng = ready_engine()
        eng.day_pnl = -90000.0  # 8% seema paar
        r = eng.on_signal(sig())
        self.assertEqual(r["status"], "BLOCK")
        self.assertEqual(eng.adapter.orders, {})

    def test_lot_too_big_block_and_lot_floor(self):
        eng = ready_engine()
        r = eng.on_signal(sig(lot_size=100000.0))
        self.assertEqual(r["status"], "BLOCK")
        s = size_position(1000000.0, Signal(
            "XAU_USD", "UP", 2650.0, lot_size=10.0))
        self.assertEqual(s["quantity"] % 10.0, 0.0)
        self.assertLessEqual(s["notional"], 150000.0)
        self.assertLessEqual(s["risk_amount"], 40000.0 + 1e-6)

    def test_tick_rounding_keeps_limits(self):
        s = size_position(1000000.0, Signal(
            "XAU_USD", "UP", 2650.0, tick_size=0.25))
        for price in (s["stop_loss_price"], s["objective_price"]):
            self.assertAlmostEqual(price / 0.25, round(price / 0.25),
                                   places=6)
        self.assertLessEqual(s["risk_amount"], 40000.0 + 1e-6)
        self.assertLessEqual(s["objective_amount"], 70000.0 + 1e-6)


class _NoCloseAdapter:
    broker = "paper"

    def __init__(self):
        self.calls = 0

    def place_order(self, intent):
        self.calls += 1
        return {"status": "FILLED_PAPER", "order_id": "MOCK-1",
                "network_call": False}


class _UnverifiedCloseAdapter(_NoCloseAdapter):
    def close_position(self, order_id, exit_price):
        return {"status": "CLOSED_PAPER", "order_id": order_id,
                "verified": False}


class TestKillSwitchVerify(unittest.TestCase):
    def _engine_with_position(self, adapter):
        eng = AutoEngine("c1", "paper", "paper", "KE", 1000000.0, adapter)
        eng.grant_consent("v1")
        eng.set_auto(True)
        r = eng.on_signal(sig())
        self.assertEqual(r["status"], "FILLED_PAPER")
        return eng

    def test_kill_verified_close_paper(self):
        eng = ready_engine()
        eng.on_signal(sig())
        out = eng.emergency_stop("test")
        self.assertEqual(len(out["closed_positions"]), 1)
        self.assertEqual(out["unverified_closes"], [])
        self.assertEqual(len(eng.positions), 0)

    def test_kill_unverified_position_stays_open_new_blocked(self):
        eng = self._engine_with_position(_UnverifiedCloseAdapter())
        out = eng.emergency_stop("test")
        self.assertEqual(out["closed_positions"], [])
        self.assertEqual(len(out["unverified_closes"]), 1)
        self.assertEqual(len(eng.positions), 1)  # band nahi maani gayi
        eng.set_auto(True)
        r = eng.on_signal(sig())
        self.assertEqual(r["status"], "BLOCK")   # naye order band
        self.assertEqual(eng.adapter.calls, 1)

    def test_kill_no_close_route_unverified(self):
        eng = self._engine_with_position(_NoCloseAdapter())
        out = eng.emergency_stop("test")
        self.assertEqual(len(out["unverified_closes"]), 1)
        self.assertEqual(len(eng.positions), 1)

    def test_verify_close_result_strict(self):
        self.assertTrue(verify_close_result(
            {"status": "CLOSED_PAPER", "order_id": "A", "verified": True},
            "A")[0])
        for bad in ({"status": "CLOSED_PAPER", "order_id": "B",
                     "verified": True},
                    {"status": "SENT", "order_id": "A", "verified": True},
                    {"status": "CLOSED_PAPER", "order_id": "A"},
                    None, "closed"):
            self.assertFalse(verify_close_result(bad, "A")[0], str(bad))


class TestLiveLockedEverywhere(unittest.TestCase):
    def test_geo_live_disabled_even_if_approved_set(self):
        geo = GeoBlock(approved_live_countries={"KE", "AE"})
        for cc in ("KE", "AE", "IN", "GB"):
            self.assertEqual(geo.check(cc, "forex", "live").status,
                             "DISABLED", cc)

    def test_risk_engine_live_disabled(self):
        eng = RiskEngine()
        d = eng.evaluate(intent(mode="live"), account(), auto_on=True,
                         consent_decision=ConsentGate().check(
                             "c1", "paper", "live"),
                         kill_decision=KillSwitch().check("c1"),
                         market_snapshot=snap(), now=NOW)
        self.assertEqual(d.status, "DISABLED")

    def test_pipeline_duplicate_and_stale_block(self):
        pipe = OrderPipeline(GeoBlock(), ConsentGate(), KillSwitch(),
                             RiskGuard(), OrderLog())
        pipe.consent.grant("c1", "paper", "paper", "v1")
        adapter = PaperAdapter()
        adapter.enable_demo()
        r1 = pipe.submit(intent(), account(), adapter,
                         market_snapshot=snap(), require_market_snapshot=True,
                         now=NOW)
        self.assertEqual(r1["status"], "FILLED_PAPER")
        r2 = pipe.submit(intent(), account(), adapter,
                         market_snapshot=snap(), require_market_snapshot=True,
                         now=NOW)
        self.assertEqual(r2["status"], "BLOCK")  # duplicate id
        r3 = pipe.submit(intent(client_order_id="ord-2"), account(),
                         adapter, market_snapshot=snap(age=3600),
                         require_market_snapshot=True, now=NOW)
        self.assertEqual(r3["status"], "BLOCK")  # stale
        self.assertEqual(len(adapter.orders), 1)

    def test_backend_client_snapshot_ignored(self):
        be = Backend(country_gate=CountryAccessGate(
            permitted_bot_countries={"KE"}))
        _, reg = be.dispatch(
            "POST", "/auth/register",
            {"email": "r@example.com", "password": "demo-pass-123"},
            server_context={"product": "BOT", "country": "KE",
                            "country_source": "kyc_record"})
        cid = reg["customer_id"]
        be.dispatch("POST", "/consent", {"customer_id": cid})
        be.dispatch("POST", "/auto/toggle",
                    {"customer_id": cid, "on": True})
        # Client body mein verified snapshot ka daava: maanya nahi.
        _, r = be.dispatch(
            "POST", "/signal",
            {"customer_id": cid, "instrument": "XAU_USD",
             "direction": "UP", "entry_price": 2650.0,
             "market_snapshot": {"verified": True}})
        self.assertEqual(r["status"], "BLOCK")
        # Server snapshot ke saath lawful paper raasta chalta hai.
        _, r = be.dispatch(
            "POST", "/signal",
            {"customer_id": cid, "instrument": "XAU_USD",
             "direction": "UP", "entry_price": 2650.0},
            server_context={"market_snapshot": MarketSnapshot(
                "XAU_USD", 2650.0, time.time(), "paper_simulation", True)})
        self.assertEqual(r["status"], "FILLED_PAPER")


if __name__ == "__main__":
    unittest.main(verbosity=2)

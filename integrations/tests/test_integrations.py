"""
Unit / mock tests — bina account, bina key, bina network.

Chalao (integrations folder ke upar wale folder se):
    python3 -m unittest discover -s integrations/tests -v
ya seedha:
    python3 integrations/tests/test_integrations.py
"""

import os
import sys
import unittest
import unittest.mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from integrations.core import (  # noqa: E402
    AccountState, ConsentGate, GeoBlock, KeyVault, KeyVaultError,
    KillSwitch, OrderIntent, OrderLog, OrderPipeline, RiskGuard,
)
from integrations.adapters.base import LiveLockedError  # noqa: E402
from integrations.adapters.oanda_practice import OandaPracticeAdapter  # noqa: E402
from integrations.adapters.ig_demo import IgDemoAdapter  # noqa: E402
from integrations.adapters.binance_testnet import BinanceTestnetAdapter  # noqa: E402


def make_intent(**over):
    base = dict(customer_id="cust1", broker="oanda", instrument="EUR_USD",
                direction="UP", quantity=1000, notional=1000.0,
                risk_amount=300.0, stop_loss_price=1.0800,
                objective_price=1.0950, product="forex", mode="demo",
                country="AE")
    base.update(over)
    return OrderIntent(**base)


def make_account(**over):
    base = dict(balance=10000.0, open_exposure=0.0, day_pnl=0.0,
                trades_today=0)
    base.update(over)
    return AccountState(**base)


class MockAdapter:
    broker = "oanda"

    def __init__(self):
        self.calls = []

    def place_order(self, intent):
        self.calls.append(intent)
        return {"status": "SENT_DEMO", "network_call": False}


def make_pipeline():
    log = OrderLog()
    pipe = OrderPipeline(GeoBlock(), ConsentGate(), KillSwitch(),
                         RiskGuard(), log)
    return pipe, log


class TestConsentGate(unittest.TestCase):
    def test_consent_bina_order_ruka(self):
        pipe, _ = make_pipeline()
        adapter = MockAdapter()
        result = pipe.submit(make_intent(), make_account(), adapter)
        self.assertEqual(result["status"], "BLOCK")
        self.assertFalse(result["adapter_called"])
        self.assertEqual(adapter.calls, [])

    def test_consent_ke_baad_demo_order_gaya(self):
        pipe, _ = make_pipeline()
        pipe.consent.grant("cust1", "oanda", "demo", "terms-v1")
        adapter = MockAdapter()
        result = pipe.submit(make_intent(), make_account(), adapter)
        self.assertEqual(result["status"], "SENT_DEMO")
        self.assertEqual(len(adapter.calls), 1)

    def test_demo_consent_live_consent_nahi(self):
        gate = ConsentGate()
        gate.grant("cust1", "oanda", "demo", "terms-v1")
        self.assertFalse(gate.check("cust1", "oanda", "live").allowed)

    def test_consent_revoke_block(self):
        gate = ConsentGate()
        gate.grant("cust1", "oanda", "demo", "terms-v1")
        gate.revoke("cust1", "oanda", "demo")
        self.assertFalse(gate.check("cust1", "oanda", "demo").allowed)


class TestRiskGuard(unittest.TestCase):
    def test_risk_4_percent_se_upar_block(self):
        guard = RiskGuard()
        d = guard.check(make_intent(risk_amount=401.0), make_account())
        self.assertEqual(d.status, "BLOCK")  # 4% of 10000 = 400

    def test_risk_4_percent_ke_andar_allow(self):
        guard = RiskGuard()
        d = guard.check(make_intent(risk_amount=400.0), make_account())
        self.assertTrue(d.allowed)

    def test_capital_15_percent_se_upar_block(self):
        guard = RiskGuard(capital_choice_pct=15.0)
        d = guard.check(make_intent(notional=1501.0), make_account())
        self.assertEqual(d.status, "BLOCK")

    def test_capital_choice_galat_value_reject(self):
        with self.assertRaises(ValueError):
            RiskGuard(capital_choice_pct=20.0)

    def test_kul_exposure_25_percent_cap_block(self):
        guard = RiskGuard(capital_choice_pct=25.0)
        d = guard.check(make_intent(notional=1000.0),
                        make_account(open_exposure=2000.0))  # kul 3000 > 2500
        self.assertEqual(d.status, "BLOCK")

    def test_max_daily_loss_block(self):
        guard = RiskGuard(max_daily_loss_pct=8.0)
        d = guard.check(make_intent(), make_account(day_pnl=-800.0))
        self.assertEqual(d.status, "BLOCK")

    def test_stop_loss_bina_block(self):
        guard = RiskGuard()
        d = guard.check(make_intent(stop_loss_price=None), make_account())
        self.assertEqual(d.status, "BLOCK")

    def test_daily_trade_limit_wait(self):
        guard = RiskGuard(max_trades_per_day=4)
        d = guard.check(make_intent(), make_account(trades_today=4))
        self.assertEqual(d.status, "WAIT")


class TestKillSwitch(unittest.TestCase):
    def test_kill_switch_sab_band_phir_release(self):
        pipe, _ = make_pipeline()
        pipe.consent.grant("cust1", "oanda", "demo", "terms-v1")
        adapter = MockAdapter()
        pipe.kill.engage("emergency test", by="customer")
        r1 = pipe.submit(make_intent(), make_account(), adapter)
        self.assertEqual(r1["status"], "BLOCK")
        self.assertEqual(adapter.calls, [])
        pipe.kill.release(by="customer")
        r2 = pipe.submit(make_intent(), make_account(), adapter)
        self.assertEqual(r2["status"], "SENT_DEMO")


class TestGeoBlock(unittest.TestCase):
    def test_restricted_desh_har_mode_band(self):
        geo = GeoBlock()
        for cc in ("IR", "KP", "CU", "RU", "BY", "BE"):
            self.assertEqual(geo.check(cc, "forex", "demo").status, "DISABLED", cc)
            self.assertEqual(geo.check(cc, "forex", "live").status, "DISABLED", cc)

    def test_restricted_region_band(self):
        geo = GeoBlock()
        for region in ("Crimea", "Donetsk", "Luhansk"):
            self.assertEqual(
                geo.check("UA", "forex", "demo", region).status, "DISABLED")

    def test_india_forex_live_band_paper_chalu(self):
        geo = GeoBlock()
        self.assertEqual(geo.check("IN", "forex", "live").status, "DISABLED")
        self.assertEqual(geo.check("IN", "cfd", "live").status, "DISABLED")
        self.assertTrue(geo.check("IN", "forex", "paper").allowed)

    def test_approval_bina_sab_desh_live_disabled_default(self):
        geo = GeoBlock()  # approved suchi khaali = aaj ki asal sthiti
        for cc in ("AE", "GB", "US", "AU", "SG", "ZA"):
            self.assertEqual(geo.check(cc, "forex", "live").status, "DISABLED", cc)
        # demo phir bhi chal sakta hai (asli paisa nahi)
        self.assertTrue(geo.check("AE", "forex", "demo").allowed)

    def test_desh_ajnabi_block(self):
        self.assertFalse(GeoBlock().check("", "forex", "demo").allowed)


class TestOandaPractice(unittest.TestCase):
    def test_payload_sahi_up(self):
        payload = OandaPracticeAdapter.build_order_payload(make_intent())
        order = payload["order"]
        self.assertEqual(order["type"], "MARKET")
        self.assertEqual(order["instrument"], "EUR_USD")
        self.assertEqual(order["units"], "1000")
        self.assertEqual(order["stopLossOnFill"]["price"], "1.08000")
        self.assertEqual(order["takeProfitOnFill"]["price"], "1.09500")

    def test_payload_down_negative_units(self):
        payload = OandaPracticeAdapter.build_order_payload(
            make_intent(direction="DOWN"))
        self.assertEqual(payload["order"]["units"], "-1000")

    def test_default_disabled_network_nahi(self):
        calls = []
        adapter = OandaPracticeAdapter(
            transport=lambda *a: calls.append(a) or (201, {}))
        result = adapter.place_order(make_intent())
        self.assertEqual(result["status"], "DISABLED")
        self.assertFalse(result["network_call"])
        self.assertEqual(calls, [])

    def test_token_bina_network_nahi(self):
        calls = []
        adapter = OandaPracticeAdapter(
            transport=lambda *a: calls.append(a) or (201, {}))
        adapter.enable_demo()
        with unittest.mock.patch.dict(os.environ, {}, clear=True):
            result = adapter.place_order(make_intent())
        self.assertEqual(result["status"], "DISABLED")
        self.assertEqual(calls, [])

    def test_mock_transport_practice_host_par_gaya(self):
        seen = {}

        def fake_transport(method, url, headers, body):
            seen.update(method=method, url=url, headers=headers, body=body)
            return 201, {"orderFillTransaction": {"id": "1"}}

        adapter = OandaPracticeAdapter(transport=fake_transport)
        adapter.enable_demo()
        env = {"OANDA_PRACTICE_TOKEN": "demo-token",
               "OANDA_PRACTICE_ACCOUNT_ID": "101-001-0000000-001"}
        with unittest.mock.patch.dict(os.environ, env, clear=True):
            result = adapter.place_order(make_intent())
        self.assertEqual(result["status"], "SENT_DEMO")
        self.assertTrue(seen["url"].startswith(
            "https://api-fxpractice.oanda.com/v3/accounts/"))
        self.assertNotIn("api-fxtrade", seen["url"])  # live host kabhi nahi

    def test_live_mode_taala(self):
        with self.assertRaises(LiveLockedError):
            OandaPracticeAdapter(mode="live")


class TestIgDemo(unittest.TestCase):
    def test_payload_sahi(self):
        intent = make_intent(instrument="CS.D.EURUSD.MINI.IP", quantity=1)
        payload = IgDemoAdapter.build_order_payload(intent)
        self.assertEqual(payload["epic"], "CS.D.EURUSD.MINI.IP")
        self.assertEqual(payload["direction"], "BUY")
        self.assertEqual(payload["orderType"], "MARKET")
        self.assertEqual(payload["stopLevel"], 1.0800)
        down = IgDemoAdapter.build_order_payload(
            make_intent(instrument="CS.D.EURUSD.MINI.IP", direction="DOWN"))
        self.assertEqual(down["direction"], "SELL")

    def test_default_disabled_network_nahi(self):
        calls = []
        adapter = IgDemoAdapter(transport=lambda *a: calls.append(a) or (200, {}))
        result = adapter.place_order(make_intent())
        self.assertEqual(result["status"], "DISABLED")
        self.assertEqual(calls, [])

    def test_session_password_store_nahi_hota(self):
        def fake_transport(method, url, headers, body):
            return 200, {"_headers": {"CST": "cst-demo",
                                      "X-SECURITY-TOKEN": "tok-demo"}}

        adapter = IgDemoAdapter(transport=fake_transport)
        adapter.enable_demo()
        with unittest.mock.patch.dict(
                os.environ, {"IG_DEMO_API_KEY": "demo-key"}, clear=True):
            result = adapter.create_session("demo-user", "demo-password")
        self.assertEqual(result["status"], "SESSION_DEMO")
        self.assertTrue(result["session_tokens_received"])
        # password object ki kisi bhi jagah nahi milna chahiye
        self.assertNotIn("demo-password", repr(adapter))
        self.assertNotIn("demo-password", str(adapter.__dict__))

    def test_live_mode_taala(self):
        with self.assertRaises(LiveLockedError):
            IgDemoAdapter(mode="live")


class TestBinanceTestnet(unittest.TestCase):
    # Fixed vector: secret/query neeche diye hain, signature pehle se
    # hisaab karke bandha gaya hai (regression saboot).
    SECRET = "test-secret-demo-only"
    QS = ("symbol=BTCUSDT&side=BUY&type=MARKET&quantity=0.001"
          "&timestamp=1700000000000&recvWindow=5000")
    SIG = "6ecb416f203a7a29df86690bdc220374bdb500f82a22265f2cde027d8b279262"

    def test_sign_sahi_fixed_vector(self):
        self.assertEqual(BinanceTestnetAdapter.sign(self.QS, self.SECRET),
                         self.SIG)

    def test_payload_aur_signed_query_sahi(self):
        adapter = BinanceTestnetAdapter()
        intent = make_intent(broker="binance", instrument="BTCUSDT",
                             quantity=0.001, product="crypto_spot",
                             mode="testnet")
        qs = adapter.build_signed_query(intent, self.SECRET,
                                        timestamp_ms=1700000000000)
        self.assertEqual(qs, self.QS + "&signature=" + self.SIG)

    def test_withdrawal_on_key_reject(self):
        result = BinanceTestnetAdapter.verify_permissions(
            {"enableWithdrawals": True, "enableSpotAndMarginTrading": True})
        self.assertEqual(result["status"], "BLOCK")
        ok = BinanceTestnetAdapter.verify_permissions(
            {"enableWithdrawals": False, "enableSpotAndMarginTrading": True})
        self.assertEqual(ok["status"], "ALLOW")

    def test_default_disabled_network_nahi(self):
        calls = []
        adapter = BinanceTestnetAdapter(
            transport=lambda *a: calls.append(a) or (200, {}))
        result = adapter.place_order(make_intent(broker="binance",
                                                 mode="testnet"))
        self.assertEqual(result["status"], "DISABLED")
        self.assertEqual(calls, [])

    def test_mock_transport_testnet_host_par_gaya(self):
        seen = {}

        def fake_transport(method, url, headers, body):
            seen.update(method=method, url=url, headers=headers)
            return 200, {"orderId": 1, "status": "FILLED"}

        adapter = BinanceTestnetAdapter(transport=fake_transport)
        adapter.enable_demo()
        env = {"BINANCE_TESTNET_API_KEY": "demo-key",
               "BINANCE_TESTNET_API_SECRET": self.SECRET}
        intent = make_intent(broker="binance", instrument="BTCUSDT",
                             quantity=0.001, product="crypto_spot",
                             mode="testnet")
        with unittest.mock.patch.dict(os.environ, env, clear=True):
            result = adapter.place_order(intent)
        self.assertEqual(result["status"], "SENT_TESTNET")
        self.assertTrue(seen["url"].startswith(
            "https://testnet.binance.vision/api/v3/order?"))
        self.assertNotIn("api.binance.com", seen["url"])  # live host kabhi nahi
        self.assertIn("signature=", seen["url"])

    def test_live_mode_taala(self):
        with self.assertRaises(LiveLockedError):
            BinanceTestnetAdapter(mode="live")


class TestKeyVault(unittest.TestCase):
    def test_roundtrip(self):
        vault = KeyVault(master_key=b"demo-master-key-0123456789")
        vault.store_key("cust1", "binance", "api-key-123", "api-secret-456",
                        permissions={"withdrawal": False, "trade": True})
        fetched = vault.fetch_key("cust1", "binance")
        self.assertEqual(fetched["api_key"], "api-key-123")
        self.assertEqual(fetched["api_secret"], "api-secret-456")

    def test_tamper_pakda_gaya(self):
        vault = KeyVault(master_key=b"demo-master-key-0123456789")
        vault.store_key("cust1", "binance", "api-key-123", "api-secret-456",
                        permissions={"withdrawal": False})
        blob = vault._store[("cust1", "binance")]
        blob["cipher"] = "00" + blob["cipher"][2:]
        with self.assertRaises(KeyVaultError):
            vault.fetch_key("cust1", "binance")

    def test_withdrawal_on_key_reject(self):
        vault = KeyVault(master_key=b"demo-master-key-0123456789")
        with self.assertRaises(KeyVaultError):
            vault.store_key("cust1", "binance", "k", "s",
                            permissions={"enableWithdrawals": True})

    def test_password_otp_private_key_kabhi_store_nahi(self):
        vault = KeyVault(master_key=b"demo-master-key-0123456789")
        for bad in ("password", "otp", "private_key", "seed_phrase"):
            with self.assertRaises(KeyVaultError, msg=bad):
                vault.store_key("cust1", "binance", "k", "s",
                                permissions={bad: "x"})

    def test_repr_mein_key_nahi_dikhti(self):
        vault = KeyVault(master_key=b"demo-master-key-0123456789")
        vault.store_key("cust1", "binance", "api-key-123", "api-secret-456",
                        permissions={"withdrawal": False})
        self.assertNotIn("api-key-123", repr(vault))
        self.assertNotIn("api-secret-456", repr(vault))


class TestOrderLog(unittest.TestCase):
    def test_har_order_record_aur_secret_redacted(self):
        pipe, log = make_pipeline()
        pipe.consent.grant("cust1", "oanda", "demo", "terms-v1")
        pipe.submit(make_intent(), make_account(), MockAdapter())
        events = [e["event"] for e in log.entries]
        self.assertIn("order_intent", events)
        self.assertIn("gate_decision", events)
        self.assertIn("adapter_result", events)
        log.record("debug", {"api_key": "super-secret", "note": "ok"})
        last = log.entries[-1]["data"]
        self.assertEqual(last["api_key"], "***REDACTED***")
        self.assertEqual(last["note"], "ok")


if __name__ == "__main__":
    unittest.main(verbosity=2)

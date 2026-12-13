"""India legal adapters — mock test, bina account/key/network asal order nahi.
Chalao: python3 -m unittest discover -s integrations/tests -v
"""
import os
import sys
import unittest
import unittest.mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from integrations.core import OrderIntent  # noqa: E402
from integrations.adapters.base import LiveLockedError  # noqa: E402
from integrations.adapters.dhan_india import DhanIndiaAdapter  # noqa: E402
from integrations.adapters.coindcx_india import CoinDCXIndiaAdapter  # noqa: E402
from integrations.adapters.india_instruments import (  # noqa: E402
    lookup, resolve_security_id, risk_objective_prices)


def intent(**over):
    base = dict(customer_id="custIN", broker="dhan", instrument="GOLDM",
                direction="UP", quantity=1, notional=150000.0,
                risk_amount=40000.0, stop_loss_price=144000.0,
                objective_price=160500.0, product="mcx_commodity",
                mode="paper", country="IN")
    base.update(over)
    return OrderIntent(**base)


class MockTransport:
    def __init__(self):
        self.calls = []

    def __call__(self, method, url, headers, body):
        self.calls.append((method, url, headers, body))
        return 200, {"orderId": "MOCK-1", "orderStatus": "PENDING"}


ENV = {"DHAN_CLIENT_ID": "test-client", "DHAN_ACCESS_TOKEN": "test-token",
       "COINDCX_API_KEY": "test-key", "COINDCX_API_SECRET": "test-secret"}


class TestInstruments(unittest.TestCase):
    def test_mcx_gold_crude_mapping(self):
        self.assertEqual(lookup("GOLD")["segment"], "MCX_COMM")
        self.assertEqual(lookup("CRUDEOIL")["lot"], 100)
        self.assertEqual(lookup("CRUDEOILM")["lot"], 10)

    def test_nse_currency_mapping(self):
        self.assertEqual(lookup("USDINR")["lot"], 1000)
        self.assertEqual(lookup("JPYINR")["lot"], 100000)

    def test_offshore_suchi_mein_nahi(self):
        self.assertIsNone(lookup("XAUUSD"))

    def test_security_id_resolve(self):
        rows = [{"SEM_TRADING_SYMBOL": "GOLDM", "SEM_SMST_SECURITY_ID": "999"}]
        self.assertEqual(resolve_security_id("GOLDM", rows), "999")
        self.assertIsNone(resolve_security_id("GOLD", rows))

    def test_risk4_objective7_price(self):
        sl, tgt = risk_objective_prices(100.0, "UP")
        self.assertEqual((sl, tgt), (96.0, 107.0))
        sl, tgt = risk_objective_prices(100.0, "DOWN")
        self.assertEqual((sl, tgt), (104.0, 93.0))


class TestDhan(unittest.TestCase):
    def test_live_mode_taala(self):
        with self.assertRaises(LiveLockedError):
            DhanIndiaAdapter(mode="live")

    def test_default_disabled(self):
        a = DhanIndiaAdapter(transport=MockTransport())
        r = a.place_order(intent(), security_id="999", entry_price=150000)
        self.assertEqual(r["status"], "DISABLED")
        self.assertFalse(r["network_call"])

    def test_bina_mock_network_band(self):
        a = DhanIndiaAdapter()
        a.enable_demo()
        with unittest.mock.patch.dict(os.environ, ENV):
            r = a.place_order(intent(), security_id="999", entry_price=150000)
        self.assertEqual(r["status"], "DISABLED")
        self.assertIn("mock", r["reason"])

    def test_offshore_block(self):
        a = DhanIndiaAdapter(transport=MockTransport())
        a.enable_demo()
        with unittest.mock.patch.dict(os.environ, ENV):
            r = a.place_order(intent(instrument="XAUUSD"),
                              security_id="1", entry_price=1)
        self.assertEqual(r["status"], "DISABLED")
        self.assertIn("offshore", r["reason"])

    def test_super_order_mock_sl_target(self):
        mock = MockTransport()
        a = DhanIndiaAdapter(transport=mock)
        a.enable_demo()
        with unittest.mock.patch.dict(os.environ, ENV):
            r = a.place_order(intent(), security_id="999", entry_price=150000)
        self.assertEqual(r["status"], "SENT_MOCK")
        method, url, headers, body = mock.calls[0]
        self.assertEqual(method, "POST")
        self.assertTrue(url.endswith("/super/orders"))
        self.assertEqual(body["exchangeSegment"], "MCX_COMM")
        self.assertEqual(body["stopLossPrice"], 144000.0)
        self.assertEqual(body["targetPrice"], 160500.0)
        self.assertEqual(body["transactionType"], "BUY")

    def test_currency_order_mock(self):
        mock = MockTransport()
        a = DhanIndiaAdapter(transport=mock)
        a.enable_demo()
        with unittest.mock.patch.dict(os.environ, ENV):
            r = a.place_order(
                intent(instrument="USDINR", product="india_currency",
                       quantity=1, notional=95000.0, risk_amount=3800.0,
                       stop_loss_price=91.2, objective_price=101.65),
                security_id="10093", entry_price=95.0)
        self.assertEqual(r["status"], "SENT_MOCK")
        self.assertEqual(mock.calls[0][3]["exchangeSegment"], "NSE_CURRENCY")

    def test_modify_cancel_positions_holdings_mock(self):
        mock = MockTransport()
        a = DhanIndiaAdapter(transport=mock)
        a.enable_demo()
        with unittest.mock.patch.dict(os.environ, ENV):
            self.assertEqual(a.modify_order("MOCK-1", quantity=1,
                                            price=149000)["status"],
                             "SENT_MOCK")
            self.assertEqual(a.cancel_order("MOCK-1")["status"], "SENT_MOCK")
            self.assertEqual(a.positions()["status"], "SENT_MOCK")
            self.assertEqual(a.holdings()["status"], "SENT_MOCK")
        self.assertEqual([c[0] for c in mock.calls],
                         ["PUT", "DELETE", "GET", "GET"])

    def test_bina_credential_network_nahi(self):
        mock = MockTransport()
        a = DhanIndiaAdapter(transport=mock)
        a.enable_demo()
        with unittest.mock.patch.dict(os.environ, {}, clear=True):
            r = a.place_order(intent(), security_id="999", entry_price=150000)
        self.assertEqual(r["status"], "DISABLED")
        self.assertEqual(mock.calls, [])

    def test_bina_sl_payload_nahi(self):
        with self.assertRaises(ValueError):
            DhanIndiaAdapter.build_super_order_payload(
                intent(stop_loss_price=None), "999", 150000)


class TestCoinDCX(unittest.TestCase):
    def test_live_mode_taala(self):
        with self.assertRaises(LiveLockedError):
            CoinDCXIndiaAdapter(mode="live")

    def test_inr_spot_mock_order_signature(self):
        mock = MockTransport()
        a = CoinDCXIndiaAdapter(transport=mock)
        a.enable_demo()
        it = intent(broker="coindcx", instrument="BTCINR", quantity=0.001,
                    notional=5000.0, risk_amount=200.0,
                    stop_loss_price=4800000.0, objective_price=5350000.0,
                    product="crypto_spot")
        with unittest.mock.patch.dict(os.environ, ENV):
            r = a.place_order(it)
        self.assertEqual(r["status"], "SENT_MOCK")
        method, url, headers, body = mock.calls[0]
        self.assertTrue(url.endswith("/exchange/v1/orders/create"))
        self.assertEqual(body["market"], "BTCINR")
        self.assertIn("X-AUTH-SIGNATURE", headers)
        self.assertNotIn("test-secret", str(headers))

    def test_non_inr_block(self):
        a = CoinDCXIndiaAdapter(transport=MockTransport())
        a.enable_demo()
        it = intent(broker="coindcx", instrument="BTCUSDT", quantity=0.001,
                    notional=5000.0, risk_amount=200.0,
                    product="crypto_spot")
        with unittest.mock.patch.dict(os.environ, ENV):
            r = a.place_order(it)
        self.assertEqual(r["status"], "DISABLED")

    def test_withdrawal_on_reject(self):
        r = CoinDCXIndiaAdapter.verify_permissions({"withdrawal": True})
        self.assertEqual(r["status"], "BLOCK")
        r = CoinDCXIndiaAdapter.verify_permissions({"withdrawal": False})
        self.assertEqual(r["status"], "ALLOW")

    def test_bina_mock_network_band(self):
        a = CoinDCXIndiaAdapter()
        a.enable_demo()
        it = intent(broker="coindcx", instrument="BTCINR", quantity=0.001,
                    notional=5000.0, risk_amount=200.0,
                    product="crypto_spot")
        with unittest.mock.patch.dict(os.environ, ENV):
            r = a.place_order(it)
        self.assertEqual(r["status"], "DISABLED")


if __name__ == "__main__":
    unittest.main()

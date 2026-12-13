"""Adapter suraksha test — sirf mock transport, asal network/secret/
order bilkul nahi. Timeout/galat JSON/unknown jawab success kabhi
nahi; accepted/filled/protected teen alag sthiti."""
import os
import sys
import unittest
import unittest.mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from integrations.backend import Backend  # noqa: E402
from integrations.core import (  # noqa: E402
    KeyVault, KeyVaultError, OrderIntent, check_withdrawal_disabled,
)
from integrations.adapters.base import (  # noqa: E402
    MAX_RESPONSE_BYTES, LiveLockedError, TransportError,
    TransportResponse, normalize_transport_result, parse_json_bytes,
    sanitize,
)
from integrations.adapters.binance_testnet import BinanceTestnetAdapter  # noqa: E402
from integrations.adapters.coindcx_india import CoinDCXIndiaAdapter  # noqa: E402
from integrations.adapters.ctrader_demo import CTraderDemoAdapter  # noqa: E402
from integrations.adapters.ig_demo import IgDemoAdapter  # noqa: E402
from integrations.adapters.oanda_practice import OandaPracticeAdapter  # noqa: E402

OANDA_ENV = {"OANDA_PRACTICE_TOKEN": "oanda-demo-token-xyz",
             "OANDA_PRACTICE_ACCOUNT_ID": "101-001-0000000-001"}
IG_ENV = {"IG_DEMO_API_KEY": "ig-demo-key-xyz",
          "IG_DEMO_CST": "cst-demo-xyz",
          "IG_DEMO_SECURITY_TOKEN": "sec-demo-xyz"}
BINANCE_ENV = {"BINANCE_TESTNET_API_KEY": "bin-demo-key-xyz",
               "BINANCE_TESTNET_API_SECRET": "bin-demo-secret-xyz"}


def intent(**over):
    base = dict(customer_id="cust1", broker="oanda", instrument="EUR_USD",
                direction="UP", quantity=1000, notional=1000.0,
                risk_amount=40.0, stop_loss_price=1.0800,
                objective_price=1.0950, product="forex", mode="demo",
                country="AE", client_order_id="cid-1")
    base.update(over)
    return OrderIntent(**base)


def oanda_adapter(transport):
    adapter = OandaPracticeAdapter(transport=transport)
    adapter.enable_demo()
    return adapter


class TestTransportContract(unittest.TestCase):
    def test_parse_json_sahi_aur_list(self):
        self.assertEqual(parse_json_bytes(b'{"a": 1}'), {"a": 1})
        self.assertEqual(parse_json_bytes(b'[1, 2]'), {"items": [1, 2]})
        self.assertEqual(parse_json_bytes(b""), {})

    def test_parse_json_galat_bada_scalar_block(self):
        for raw, code in ((b"{galat", "invalid_json"),
                          (b"x" * (MAX_RESPONSE_BYTES + 1),
                           "response_too_large"),
                          (b'"sirf-string"', "unknown_response_shape")):
            with self.assertRaises(TransportError) as ctx:
                parse_json_bytes(raw)
            self.assertEqual(ctx.exception.code, code)
            self.assertNotIn("galat", str(ctx.exception))

    def test_normalize_headers_contract(self):
        resp = normalize_transport_result(
            (200, {"ok": True}, {"CST": "cst-1",
                                 "X-SECURITY-TOKEN": "tok-1"}))
        self.assertEqual(resp.headers["CST"], "cst-1")
        legacy = normalize_transport_result(
            (200, {"_headers": {"CST": "cst-2"}}))
        self.assertEqual(legacy.headers["CST"], "cst-2")
        self.assertNotIn("_headers", legacy.body)

    def test_normalize_unknown_aakaar_block(self):
        for bad in (None, "ok", (200,), ("200", {}), (999, {}),
                    (200, 42), TransportResponse(200, body="x")):
            with self.assertRaises(TransportError, msg=repr(bad)):
                normalize_transport_result(bad)

    def test_sanitize_secret_kahin_nahi(self):
        dirty = {"api_key": "k-123456", "note": "Bearer abcdefghij",
                 "url": "https://x/order?signature=deadbeef&symbol=BTC",
                 "nested": {"password": "p-123456",
                            "msg": "token oanda-demo-token-xyz mila"},
                 "ok": "saaf"}
        clean = sanitize(dirty, secrets=("oanda-demo-token-xyz",))
        text = str(clean)
        for secret in ("k-123456", "abcdefghij", "deadbeef",
                       "p-123456", "oanda-demo-token-xyz"):
            self.assertNotIn(secret, text)
        self.assertEqual(clean["ok"], "saaf")


class TestAuthorityAndCredentials(unittest.TestCase):
    def test_asal_transport_adhikaar_bina_enable_block(self):
        adapter = OandaPracticeAdapter()  # asal transport, call nahi hogi
        result = adapter.enable_demo()
        self.assertEqual(result["status"], "BLOCK")
        self.assertFalse(adapter.enabled)
        result = adapter.enable_demo(authority_role="SUPPORT",
                                     approval_ref="APR-1")
        self.assertEqual(result["status"], "BLOCK")
        self.assertFalse(adapter.enabled)
        result = adapter.enable_demo(authority_role="OWNER",
                                     approval_ref="APR-1")
        self.assertEqual(result["status"], "ENABLED_DEMO")
        self.assertTrue(adapter.enabled)

    def test_mock_par_galat_role_block_sahi_role_allow(self):
        adapter = OandaPracticeAdapter(transport=lambda *a: (200, {}))
        for role in ("SUPPORT", "AUDITOR", "CUSTOMER"):
            self.assertEqual(
                adapter.enable_demo(authority_role=role)["status"], "BLOCK")
            self.assertFalse(adapter.enabled)
        self.assertEqual(
            adapter.enable_demo(authority_role="ADMIN")["status"],
            "ENABLED_DEMO")

    def test_credential_bina_network_nahi(self):
        calls = []
        transport = lambda *a: calls.append(a) or (200, {})  # noqa: E731
        cases = [
            (oanda_adapter(transport), intent()),
            (IgDemoAdapter(transport=transport),
             intent(broker="ig", instrument="CS.D.EURUSD.MINI.IP")),
            (BinanceTestnetAdapter(transport=transport),
             intent(broker="binance", instrument="BTCUSDT", quantity=0.001,
                    product="crypto_spot", mode="testnet")),
        ]
        for adapter, order in cases:
            adapter.enable_demo()
            with unittest.mock.patch.dict(os.environ, {}, clear=True):
                result = adapter.place_order(order)
            self.assertEqual(result["status"], "DISABLED", adapter.broker)
            self.assertFalse(result["network_call"])
        self.assertEqual(calls, [])

    def test_live_mode_har_adapter_taala(self):
        for cls in (OandaPracticeAdapter, IgDemoAdapter,
                    BinanceTestnetAdapter, CTraderDemoAdapter):
            with self.assertRaises(LiveLockedError, msg=cls.__name__):
                cls(mode="live")

    def test_backend_live_signal_block(self):
        status, result = Backend().dispatch(
            "POST", "/signal",
            {"customer_id": "u1", "mode": "live", "instrument": "EUR_USD",
             "direction": "UP", "entry_price": 1.09},
            server_context={"product": "BOT", "country": "KE",
                            "country_source": "server_record"})
        self.assertEqual(status, 403)
        self.assertEqual(result["gate_status"], "DISABLED")
        self.assertEqual(result["live_status"], "DISABLED")


class TestIntentGuard(unittest.TestCase):
    def _check_block(self, order):
        calls = []
        adapter = oanda_adapter(
            lambda *a: calls.append(a) or (201, {}))
        with unittest.mock.patch.dict(os.environ, OANDA_ENV, clear=True):
            result = adapter.place_order(order)
        self.assertEqual(result["status"], "BLOCK")
        self.assertFalse(result["network_call"])
        self.assertEqual(calls, [])

    def test_live_intent_block(self):
        self._check_block(intent(mode="live"))

    def test_galat_broker_block(self):
        self._check_block(intent(broker="ig"))

    def test_stop_loss_bina_block(self):
        self._check_block(intent(stop_loss_price=None))

    def test_nan_quantity_block(self):
        self._check_block(intent(quantity=float("nan")))


class TestOandaStates(unittest.TestCase):
    def _place(self, transport):
        adapter = oanda_adapter(transport)
        with unittest.mock.patch.dict(os.environ, OANDA_ENV, clear=True):
            return adapter.place_order(intent())

    def test_timeout_unknown_secret_leak_nahi(self):
        def boom(*a):
            raise TimeoutError("oanda-demo-token-xyz timeout")
        result = self._place(boom)
        self.assertEqual(result["status"], "UNKNOWN")
        self.assertEqual(result["error_code"], "timeout")
        self.assertTrue(result["requires_reconciliation"])
        self.assertNotIn("oanda-demo-token-xyz", str(result))

    def test_transport_error_raw_leak_nahi(self):
        def boom(*a):
            raise RuntimeError(
                "https://x?signature=deadbeef token=oanda-demo-token-xyz")
        result = self._place(boom)
        self.assertEqual(result["status"], "UNKNOWN")
        self.assertNotIn("deadbeef", str(result))
        self.assertNotIn("oanda-demo-token-xyz", str(result))

    def test_galat_json_aur_bada_jawab_unknown(self):
        for body in (b"{galat-json", b"x" * (MAX_RESPONSE_BYTES + 1),
                     {"data": "y" * (MAX_RESPONSE_BYTES + 1)}):
            result = self._place(lambda *a, b=body: (201, b))
            self.assertEqual(result["status"], "UNKNOWN", type(body))
            self.assertFalse(result["accepted"])

    def test_http_error_rejected_sanitized(self):
        result = self._place(lambda *a: (401, {
            "errorMessage": "Bearer oanda-demo-token-xyz galat",
            "api_key": "k-123456"}))
        self.assertEqual(result["status"], "ERROR")
        self.assertEqual(result["order_state"], "REJECTED")
        self.assertNotIn("oanda-demo-token-xyz", str(result))
        self.assertNotIn("k-123456", str(result))

    def test_khaali_safal_jawab_sent_nahi_unknown(self):
        result = self._place(lambda *a: (201, {}))
        self.assertEqual(result["status"], "UNKNOWN")
        self.assertFalse(result["accepted"])
        self.assertTrue(result["requires_reconciliation"])

    def test_create_sirf_accepted_fill_protection_nahi(self):
        result = self._place(lambda *a: (201, {
            "orderCreateTransaction": {"id": "10"}}))
        self.assertEqual(result["status"], "SENT_DEMO")
        self.assertTrue(result["accepted"])
        self.assertFalse(result["filled"])
        self.assertFalse(result["protected"])
        self.assertEqual(result["order_state"], "ACCEPTED")

    def test_fill_bina_protection_saboot_protected_nahi(self):
        result = self._place(lambda *a: (201, {
            "orderFillTransaction": {"id": "11"}}))
        self.assertTrue(result["filled"])
        self.assertFalse(result["protected"])
        self.assertTrue(result["protection_required"])

    def test_fill_aur_leg_saboot_par_protected(self):
        result = self._place(lambda *a: (201, {
            "orderFillTransaction": {
                "id": "12",
                "tradeOpened": {"tradeID": "99"},
                "stopLossOnFill": {"price": "1.08000"}}}))
        self.assertTrue(result["filled"])
        self.assertTrue(result["protected"])
        self.assertEqual(result["order_state"], "PROTECTED")

    def test_reject_transaction_accepted_nahi(self):
        result = self._place(lambda *a: (201, {
            "orderRejectTransaction": {"id": "13"}}))
        self.assertEqual(result["status"], "UNKNOWN")
        self.assertFalse(result["accepted"])


class TestIgStates(unittest.TestCase):
    def test_session_headers_contract_token_leak_nahi(self):
        def transport(method, url, headers, body):
            return TransportResponse(
                200, {"accountId": "demo"},
                {"CST": "cst-live-demo", "X-SECURITY-TOKEN": "tok-live-demo"})
        adapter = IgDemoAdapter(transport=transport)
        adapter.enable_demo()
        with unittest.mock.patch.dict(
                os.environ, {"IG_DEMO_API_KEY": "ig-demo-key-xyz"},
                clear=True):
            result = adapter.create_session("demo-user", "demo-password-xyz")
        self.assertEqual(result["status"], "SESSION_DEMO")
        self.assertTrue(result["session_tokens_received"])
        for secret in ("cst-live-demo", "tok-live-demo",
                       "demo-password-xyz", "ig-demo-key-xyz"):
            self.assertNotIn(secret, str(result))
            self.assertNotIn(secret, repr(adapter))
            self.assertNotIn(secret, str(
                {k: v for k, v in adapter.__dict__.items()
                 if k not in ("_cst", "_security_token")}))

    def test_session_token_na_mile_unknown_daava_nahi(self):
        adapter = IgDemoAdapter(transport=lambda *a: (200, {}))
        adapter.enable_demo()
        with unittest.mock.patch.dict(
                os.environ, {"IG_DEMO_API_KEY": "ig-demo-key-xyz"},
                clear=True):
            result = adapter.create_session("demo-user", "demo-password-xyz")
        self.assertEqual(result["status"], "UNKNOWN")
        self.assertFalse(result["session_tokens_received"])

    def _place(self, body):
        adapter = IgDemoAdapter(transport=lambda *a: (200, body))
        adapter.enable_demo()
        order = intent(broker="ig", instrument="CS.D.EURUSD.MINI.IP",
                       quantity=1)
        with unittest.mock.patch.dict(os.environ, IG_ENV, clear=True):
            return adapter.place_order(order)

    def test_deal_reference_sirf_accepted(self):
        result = self._place({"dealReference": "REF-1"})
        self.assertEqual(result["status"], "SENT_DEMO")
        self.assertTrue(result["accepted"])
        self.assertFalse(result["filled"])
        self.assertFalse(result["protected"])
        self.assertTrue(result["confirmation_required"])

    def test_confirmation_par_filled_protected(self):
        result = self._place({"dealReference": "REF-1", "dealId": "D-1",
                              "dealStatus": "ACCEPTED",
                              "stopLevel": 1.08, "limitLevel": 1.095})
        self.assertTrue(result["filled"])
        self.assertTrue(result["protected"])

    def test_force_open_bypass_nahi(self):
        payload = IgDemoAdapter.build_order_payload(
            intent(broker="ig", instrument="CS.D.EURUSD.MINI.IP"))
        self.assertFalse(payload["forceOpen"])


class RawMockTransport:
    """Binance signed raw request pakadne wala mock — asal call nahi."""
    def __init__(self, body, status=200):
        self.body, self.status, self.calls = body, status, []

    def __call__(self, method, url, headers, body):
        raise AssertionError("raw raasta istemal hona chahiye tha")

    def request_raw(self, method, url, headers, raw_body):
        self.calls.append((method, url, headers, raw_body))
        return TransportResponse(self.status, self.body, {})


class TestBinanceStates(unittest.TestCase):
    def _place(self, body, status=200):
        transport = RawMockTransport(body, status)
        adapter = BinanceTestnetAdapter(transport=transport)
        adapter.enable_demo()
        order = intent(broker="binance", instrument="BTCUSDT",
                       quantity=0.001, product="crypto_spot",
                       mode="testnet", stop_loss_price=90000.0,
                       objective_price=110000.0)
        with unittest.mock.patch.dict(os.environ, BINANCE_ENV, clear=True):
            result = adapter.place_order(order)
        return result, transport

    def test_signed_raw_request_signature_result_mein_nahi(self):
        result, transport = self._place(
            {"orderId": 7, "status": "NEW", "executedQty": "0"})
        method, url, headers, raw = transport.calls[0]
        self.assertIn("signature=", url)
        self.assertEqual(headers["Content-Type"],
                         "application/x-www-form-urlencoded")
        self.assertEqual(raw, b"")
        self.assertNotIn("bin-demo-secret-xyz", str(result))
        self.assertNotIn("signature=", str(result))

    def test_new_sirf_accepted(self):
        result, _ = self._place(
            {"orderId": 7, "status": "NEW", "executedQty": "0"})
        self.assertEqual(result["status"], "SENT_TESTNET")
        self.assertTrue(result["accepted"])
        self.assertFalse(result["filled"])
        self.assertFalse(result["protected"])
        self.assertTrue(result["protection_required"])

    def test_filled_executed_bina_fill_nahi(self):
        result, _ = self._place(
            {"orderId": 7, "status": "FILLED", "executedQty": "0"})
        self.assertTrue(result["accepted"])
        self.assertFalse(result["filled"])

    def test_filled_saboot_par_bhi_protection_daava_nahi(self):
        result, _ = self._place(
            {"orderId": 7, "status": "FILLED", "executedQty": "0.001"})
        self.assertTrue(result["filled"])
        self.assertFalse(result["protected"])
        self.assertTrue(result["protection_required"])

    def test_unknown_status_unknown(self):
        result, _ = self._place({"orderId": 7, "status": "AJEEB"})
        self.assertEqual(result["status"], "UNKNOWN")
        self.assertFalse(result["accepted"])


class TestWithdrawalPermission(unittest.TestCase):
    def test_saboot_na_mile_wait_verified_nahi(self):
        for perms in ({}, {"trade": True}, None):
            decision = check_withdrawal_disabled(perms)
            self.assertEqual(decision.status, "WAIT", perms)
            self.assertFalse(decision.allowed)

    def test_aspasht_ya_on_block_spasht_off_allow(self):
        self.assertEqual(check_withdrawal_disabled(
            {"enableWithdrawals": "shayad"}).status, "BLOCK")
        self.assertEqual(check_withdrawal_disabled(
            {"enableWithdrawals": True}).status, "BLOCK")
        self.assertEqual(check_withdrawal_disabled(
            {"enableWithdrawals": False}).status, "ALLOW")

    def test_binance_withdrawal_on_adapter_band_network_nahi(self):
        calls = []
        adapter = BinanceTestnetAdapter(
            transport=lambda *a: calls.append(a) or (200, {}))
        adapter.enable_demo()
        result = adapter.set_permissions({"enableWithdrawals": True})
        self.assertEqual(result["status"], "BLOCK")
        self.assertFalse(adapter.enabled)
        order = intent(broker="binance", instrument="BTCUSDT",
                       quantity=0.001, product="crypto_spot",
                       mode="testnet")
        with unittest.mock.patch.dict(os.environ, BINANCE_ENV, clear=True):
            placed = adapter.place_order(order)
        self.assertEqual(placed["status"], "DISABLED")
        self.assertEqual(calls, [])

    def test_binance_permission_saboot_record(self):
        adapter = BinanceTestnetAdapter(transport=lambda *a: (200, {}))
        unknown = adapter.set_permissions({"trade": True})
        self.assertEqual(unknown["status"], "WAIT")
        self.assertFalse(unknown["permission_verified"])
        ok = adapter.set_permissions({"enableWithdrawals": False})
        self.assertEqual(ok["status"], "ALLOW")
        self.assertTrue(ok["permission_verified"])

    def test_coindcx_withdrawal_on_reject(self):
        adapter = CoinDCXIndiaAdapter(transport=lambda *a: (200, {}))
        adapter.enable_demo()
        result = adapter.set_permissions({"withdrawal": True})
        self.assertEqual(result["status"], "BLOCK")
        self.assertFalse(adapter.enabled)

    def test_vault_saboot_bina_key_store_nahi(self):
        vault = KeyVault(master_key=b"demo-master-key-0123456789")
        with self.assertRaises(KeyVaultError):
            vault.store_key("cust1", "binance", "k-1", "s-1")
        with self.assertRaises(KeyVaultError):
            vault.store_key("cust1", "binance", "k-1", "s-1",
                            permissions={"withdrawal": True})


if __name__ == "__main__":
    unittest.main()

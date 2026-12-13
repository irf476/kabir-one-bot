"""Market data + connection + order status/modify — offline mock test.
Asal public API proof working_proof.py se banta hai, yahan network nahi."""
import datetime, os, sys, unittest, unittest.mock
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from integrations.core import OrderIntent
from integrations.adapters.dhan_india import DhanIndiaAdapter
from integrations.adapters.coindcx_india import CoinDCXIndiaAdapter
from integrations.connection import VaultEntry, IST
from integrations.market_data import resolve_dhan_contract, dhan_marketfeed_payload

ENV = {"DHAN_CLIENT_ID": "test-client", "DHAN_ACCESS_TOKEN": "test-token",
       "COINDCX_API_KEY": "test-key", "COINDCX_API_SECRET": "test-secret"}

class MockTransport:
    def __init__(self): self.calls = []
    def __call__(self, method, url, headers, body):
        self.calls.append((method, url, body))
        return 200, {"orderId": "MOCK-1", "orderStatus": "PENDING"}

def intent(**over):
    base = dict(customer_id="custIN", broker="dhan", instrument="GOLDM",
                direction="UP", quantity=1, notional=150000.0,
                risk_amount=40000.0, stop_loss_price=144000.0,
                objective_price=160500.0, product="mcx_commodity",
                mode="paper", country="IN")
    base.update(over); return OrderIntent(**base)

class TestResolve(unittest.TestCase):
    ROWS = [
        {"EXCH_ID":"MCX","SEGMENT":"M","UNDERLYING_SYMBOL":"GOLDM",
         "INSTRUMENT":"FUTCOM","SM_EXPIRY_DATE":"2026-12-05",
         "SECURITY_ID":"111","DISPLAY_NAME":"GOLDM DEC FUT","LOT_SIZE":"1.0",
         "TICK_SIZE":"100","SM_FREEZE_QTY":"100"},
        {"EXCH_ID":"MCX","SEGMENT":"M","UNDERLYING_SYMBOL":"GOLDM",
         "INSTRUMENT":"FUTCOM","SM_EXPIRY_DATE":"2027-01-05",
         "SECURITY_ID":"578779","DISPLAY_NAME":"GOLDM JAN FUT","LOT_SIZE":"1.0",
         "TICK_SIZE":"100","SM_FREEZE_QTY":"100"},
    ]
    def test_nearest_expiry(self):
        r = resolve_dhan_contract(self.ROWS, "MCX", "M", "GOLDM", "FUTCOM",
                                  today=datetime.date(2026, 12, 12))
        self.assertTrue(r["resolved"]); self.assertEqual(r["security_id"], "578779")
    def test_stale_master_block(self):
        r = resolve_dhan_contract(self.ROWS, "NSE", "C", "USDINR", "FUTCUR",
                                  today=datetime.date(2026, 12, 12))
        self.assertFalse(r["resolved"])
    def test_marketfeed_payload(self):
        self.assertEqual(dhan_marketfeed_payload("MCX_COMM", ["578779"]),
                         {"MCX_COMM": [578779]})

class TestVaultGate(unittest.TestCase):
    def test_withdrawal_on_reject(self):
        v = VaultEntry("c1", "coindcx", "ref", 1, False, False)
        self.assertFalse(v.order_gate()["allowed"])
    def test_dhan_static_ip_anivarya(self):
        v = VaultEntry("c1", "dhan", "ref", 1, True, False)
        self.assertFalse(v.order_gate()["allowed"])
        v2 = VaultEntry("c1", "dhan", "ref", 1, True, True)
        self.assertTrue(v2.order_gate()["allowed"])
    def test_expired_token_band(self):
        past = datetime.datetime.now(IST) - datetime.timedelta(hours=1)
        v = VaultEntry("c1", "dhan", "ref", 1, True, True, expires_at=past)
        self.assertFalse(v.order_gate()["allowed"])
    def test_repr_secret_nahi(self):
        self.assertIn("REDACTED", repr(VaultEntry("c1","dhan","ref",1,True,True)))

class TestOrderLifecycleMock(unittest.TestCase):
    def test_dhan_status_modify_cancel(self):
        with unittest.mock.patch.dict(os.environ, ENV):
            t = MockTransport(); a = DhanIndiaAdapter(transport=t)
            a.enable_demo()
            self.assertEqual(a.place_order(intent(), security_id="578779",
                                           entry_price=150000)["status"], "SENT_MOCK")
            self.assertEqual(a.order_status("MOCK-1")["status"], "SENT_MOCK")
            self.assertEqual(a.modify_super_leg("MOCK-1", price=145000)["status"], "SENT_MOCK")
            self.assertEqual(a.cancel_super_leg("MOCK-1")["status"], "SENT_MOCK")
            urls = [c[1] for c in t.calls]
            self.assertTrue(any(u.endswith("/super/orders") for u in urls))
            self.assertTrue(any("/orders/MOCK-1" in u for u in urls))
    def test_coindcx_limit_status_active(self):
        with unittest.mock.patch.dict(os.environ, ENV):
            t = MockTransport(); a = CoinDCXIndiaAdapter(transport=t)
            a.enable_demo()
            i = intent(broker="coindcx", instrument="BTCINR", quantity=0.001,
                       product="crypto_spot")
            self.assertEqual(a.place_limit_order(i, 9000000)["status"], "SENT_MOCK")
            body = t.calls[-1][2]
            self.assertEqual(body["order_type"], "limit_order")
            self.assertEqual(body["price_per_unit"], 9000000.0)
            self.assertEqual(a.order_status("MOCK-1")["status"], "SENT_MOCK")
            self.assertEqual(a.active_orders("BTCINR")["status"], "SENT_MOCK")
            self.assertEqual(a.cancel_order("MOCK-1")["status"], "SENT_MOCK")

if __name__ == "__main__":
    unittest.main()

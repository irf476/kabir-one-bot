"""Asal API working proof chalao: python3 -m integrations.working_proof
Public API asal call hoti hai; private bina key 401 saboot; order
lifecycle mock transport par official payload shape mein. Asal paisa
order NAHI lagta. Output: WORKING-TEST-PROOF-12DEC.json"""
import datetime, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from integrations.core import OrderIntent
from integrations import market_data, connection
from integrations.adapters.dhan_india import DhanIndiaAdapter
from integrations.adapters.coindcx_india import CoinDCXIndiaAdapter

class RecordingTransport:
    def __init__(self): self.calls = []
    def __call__(self, method, url, headers, body):
        # headers mein secret hota hai — saboot mein sirf naam, value nahi
        self.calls.append({"method": method, "url": url,
                           "header_names": sorted(headers.keys()),
                           "body": body})
        return 200, {"orderId": "MOCK-ORDER-1", "orderStatus": "PENDING",
                     "note": "mock response, asal broker jawab nahi"}

def main():
    proof = {"generated_at_ist": datetime.datetime.now(connection.IST).isoformat(),
             "sach": "Public API asal chali; private bina key 401; order "
                     "lifecycle mock hai, asal order nahi laga."}
    # 1 CoinDCX public
    tick, picked = market_data.coindcx_tickers()
    proof["coindcx_public_ticker"] = tick
    proof["coindcx_btc_inr_rule"] = market_data.coindcx_market_rules("BTCINR")
    # 2 CoinDCX private bina key
    proof["coindcx_private_bina_key"] = connection.probe_coindcx_private_without_key()
    # 3 Dhan scrip master + resolve
    sm, rows = market_data.dhan_scrip_master()
    proof["dhan_scrip_master"] = sm
    proof["dhan_contracts"] = [
        market_data.resolve_dhan_contract(rows, "MCX", "M", s, "FUTCOM")
        for s in ("GOLDM", "CRUDEOILM", "GOLD", "CRUDEOIL")] + [
        market_data.resolve_dhan_contract(rows, "NSE", "C", "USDINR", "FUTCUR"),
        market_data.resolve_dhan_contract(rows, "NSE", "C", "EURINR", "FUTCUR")]
    # 4 Dhan private bina token
    proof["dhan_private_bina_token"] = connection.probe_dhan_without_token()
    # 5 Order lifecycle mock, official payload
    os.environ.setdefault("DHAN_CLIENT_ID", "DEMO-CLIENT-ID")
    os.environ.setdefault("DHAN_ACCESS_TOKEN", "DEMO-TOKEN-NOT-REAL")
    os.environ.setdefault("COINDCX_API_KEY", "DEMO-KEY-NOT-REAL")
    os.environ.setdefault("COINDCX_API_SECRET", "DEMO-SECRET-NOT-REAL")
    goldm = proof["dhan_contracts"][0]
    entry = 150000.0
    intent = OrderIntent(customer_id="demo-customer", broker="dhan",
                         instrument="GOLDM", direction="UP", quantity=1,
                         notional=entry * 10, risk_amount=40000.0,
                         stop_loss_price=entry * 0.96,
                         objective_price=entry * 1.07,
                         product="mcx_commodity", mode="paper", country="IN")
    t = RecordingTransport(); a = DhanIndiaAdapter(transport=t); a.enable_demo()
    results = [a.place_order(intent, security_id=goldm.get("security_id", ""),
                             entry_price=entry),
               a.order_status("MOCK-ORDER-1"),
               a.modify_super_leg("MOCK-ORDER-1", "STOP_LOSS_LEG", 1, entry * 0.965),
               a.cancel_super_leg("MOCK-ORDER-1", "ENTRY_LEG"),
               a.positions(), a.fundlimit()]
    proof["dhan_order_lifecycle_mock"] = {"requests": t.calls,
                                          "results": results}
    btc = picked.get("BTCINR", {})
    ltp = float(btc.get("last_price") or 0)
    cint = OrderIntent(customer_id="demo-customer", broker="coindcx",
                       instrument="BTCINR", direction="UP", quantity=0.001,
                       notional=ltp * 0.001, risk_amount=ltp * 0.001 * 0.04,
                       stop_loss_price=ltp * 0.96, objective_price=ltp * 1.07,
                       product="crypto_spot", mode="paper", country="IN")
    t2 = RecordingTransport(); c = CoinDCXIndiaAdapter(transport=t2)
    c.enable_demo()
    results2 = [c.place_order(cint),
                c.place_limit_order(
                    OrderIntent(**{**cint.__dict__, "direction": "DOWN"}),
                    round(ltp * 0.96, 2)),   # SL leg (sell limit)
                c.place_limit_order(
                    OrderIntent(**{**cint.__dict__, "direction": "DOWN"}),
                    round(ltp * 1.07, 2)),   # Target leg (sell limit)
                c.order_status("MOCK-ORDER-1"), c.active_orders("BTCINR"),
                c.cancel_order("MOCK-ORDER-1"), c.balances()]
    proof["coindcx_order_lifecycle_mock"] = {
        "entry_ltp_from_public_ticker": ltp,
        "sl_price_4pct": round(ltp * 0.96, 2),
        "target_price_7pct": round(ltp * 1.07, 2),
        "requests": t2.calls, "results": results2,
        "note": "CoinDCX spot mein bracket/modify nahi: SL+Target alag "
                "limit order, modify = cancel + naya order, OCO engine karega"}
    out = os.path.join(os.path.dirname(__file__),
                       "WORKING-TEST-PROOF-12DEC.json")
    with open(out, "w") as f:
        json.dump(proof, f, indent=2, ensure_ascii=False)
    print("proof file:", out)
    print("CoinDCX ticker HTTP", tick["http_status"], "markets",
          tick["total_markets_in_response"], "BTCINR", btc.get("last_price"))
    print("CoinDCX private bina key HTTP",
          proof["coindcx_private_bina_key"]["http_status"])
    print("Dhan scrip master HTTP", sm["http_status"], "rows", sm["total_rows"])
    for c_ in proof["dhan_contracts"]:
        print(" ", c_.get("underlying"), c_.get("resolved"),
              c_.get("security_id"), c_.get("display_name"),
              c_.get("expiry"), c_.get("latest_expiry_in_master", ""))
    for d in proof["dhan_private_bina_token"]:
        print(" ", d["endpoint"], "HTTP", d["http_status"])
    return proof

if __name__ == "__main__":
    main()

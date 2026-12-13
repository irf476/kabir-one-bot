"""Paper Auto Buy/Sell asal chala kar saboot — virtual paisa, broker nahi.

Chalao: python3 integrations/paper_proof.py  (files/ folder se)
"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from integrations.auto_engine import Signal, make_paper_engine
from integrations.market_data import MarketSnapshot


def sig(instrument, direction, price, **kw):
    kw.setdefault("market_snapshot", MarketSnapshot(
        instrument, price, time.time(), "paper_simulation", True))
    return Signal(instrument, direction, price, **kw)


def main():
    print("=" * 64)
    print("KABIR ONE BOT — PAPER AUTO BUY/SELL SABOOT (virtual, broker NAHI)")
    print("Capital ₹10,00,000 | Risk 4% = ₹40,000 | Objective 7% = ₹70,000")
    print("=" * 64)
    eng = make_paper_engine(customer_id="paper-customer-1", country="IN",
                            capital=1000000.0, capital_choice_pct=15.0)
    eng.grant_consent("v1")
    print("Consent record: haan (paper mode, terms v1)")
    print("Dashboard Auto ON:", eng.set_auto(True))

    # Trade 1: UP signal -> auto order -> Target hit
    r1 = eng.on_signal(sig("XAU_USD", "UP", 2650.0, note="paper proof 1"))
    p1 = r1["position"]
    print("\n[TRADE 1] UP XAU_USD @2650 ->", r1["status"], p1["order_id"])
    print("  Capital use ₹%.0f | Risk seema ₹%.0f | Objective ₹%.0f"
          % (p1["notional"], p1["risk_amount"], p1["objective_amount"]))
    print("  SL %.2f | Target %.2f" % (p1["stop_loss_price"],
                                         p1["objective_price"]))
    closed = eng.on_price("XAU_USD", p1["objective_price"] + 0.5)
    print("  Price target paar ->", closed[0]["status"],
          "| P&L ₹%.0f" % closed[0]["pnl"])

    # Trade 2: DOWN signal -> auto order -> SL hit
    r2 = eng.on_signal(sig("EUR_USD", "DOWN", 1.1000, note="paper proof 2"))
    p2 = r2["position"]
    print("\n[TRADE 2] DOWN EUR_USD @1.1000 ->", r2["status"], p2["order_id"])
    closed = eng.on_price("EUR_USD", p2["stop_loss_price"] + 0.0005)
    print("  Price SL paar ->", closed[0]["status"],
          "| P&L ₹%.0f (risk seema ke andar)" % closed[0]["pnl"])

    # Trade 3: WAIT -> koi order nahi; phir Kill Switch saboot
    r3 = eng.on_signal(sig("BTCUSDT", "WAIT", 97000.0,
                              product="crypto_spot"))
    print("\n[WAIT] BTCUSDT WAIT signal ->", r3["status"], "(order nahi)")
    r4 = eng.on_signal(sig("BTCUSDT", "UP", 97000.0,
                              product="crypto_spot"))
    print("[TRADE 3] UP BTCUSDT ->", r4["status"], r4["position"]["order_id"])
    out = eng.emergency_stop("paper proof kill switch")
    print("[KILL SWITCH] band position:", len(out["closed_positions"]),
          "| Auto ON ab:", eng.auto_on)

    print("\n--- ORDER HISTORY ---")
    for h in eng.order_history():
        print(" %s %s %s entry %.4f exit %.4f %s P&L ₹%.0f" % (
            h["order_id"], h["direction"], h["instrument"],
            h["entry_price"], h["exit_price"], h["status"], h["pnl"]))
    print("\n--- P&L SAAR ---")
    print(json.dumps(eng.pnl_summary(), indent=1, ensure_ascii=False))
    print("\n--- MONITORING ---")
    m = eng.monitoring()
    for k in ("mode", "country", "auto_on", "capital", "balance",
              "open_exposure", "day_pnl", "trades_today", "live_status"):
        print(" %s: %s" % (k, m[k]))
    print("\nTrade log entries:", len(eng.trade_logs()))
    print("SACH: ye PAPER hai. Asal broker/demo order NAHI hua. "
          "Demo order account-owner token ke baad hoga.")


if __name__ == "__main__":
    main()

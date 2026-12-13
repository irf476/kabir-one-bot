"""Sandbox end-to-end demo: python3 demo_sandbox.py
Kenya PENDING customer, sandbox broker, 7% risk / 4% target default.
Koi asal paisa/order nahi. Live gate band dikhega."""
from kabir_one_bot import (LiveGate, SandboxAdapter, Side, Signal,
                           TradingEngine)

adapter = SandboxAdapter(balance=100_000)
adapter.set_price("XAUUSD", 2000.0)
adapter.connect("vault:demo:broker")
engine = TradingEngine(customer_id="demo-ke-1", country="KE",
                       adapter=adapter, consent=True)
engine.set_auto(True)
res = engine.process_signal(Signal("XAUUSD", Side.BUY, stop_loss=1960.0))
print("Order:", res.status.value, res.broker_order_id,
      "fill", res.fill_price)
print("Position:", engine.snapshot()["positions"])
adapter.set_price("XAUUSD", 1955.0)
print("Tick 1955 exits:", [r.status.value
                           for r in engine.on_tick("XAUUSD", 1955.0)])
print("Balance after SL exit:", adapter.account_balance())
print("Live gate KE:", LiveGate().check("KE"))
print("Live gate IN:", LiveGate().check("IN"))

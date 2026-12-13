# Kabir One Bot — Integration Interface (ChatGPT / Strategy Module ke liye)

Ye file woh seema hai jahan bahar ka coding/strategy module judta hai.
Module sirf **Signal** deta hai; order, sizing, gate, lifecycle engine
ka kaam hai. Module seedha broker ko order nahi bhej sakta.

## 1. Signal input (strategy module → engine)

```python
from integrations.auto_engine import Signal, AutoEngine, make_paper_engine

signal = Signal(
    instrument="XAU_USD",        # broker ka symbol naam
    direction="UP",              # "UP" | "DOWN" | "WAIT" (neutral bhasha)
    entry_price=2650.0,          # signal samay ka reference price
    objective_level=2700.0,      # optional; na ho to 7% objective hisaab
    risk_level=2620.0,           # optional; na ho to 4% risk hisaab
    product="forex",             # forex | cfd | crypto_spot | index
    note="closed candle basis",
)
result = engine.on_signal(signal)   # gate + sizing + order + position
engine.on_price("XAU_USD", 2701.0)  # price feed: SL/Target lifecycle
```

Niyam: WAIT par order nahi. Bina SL order nahi. Risk 4% se zyada,
capital choice 15/25% se zyada, kul exposure 25% cap se zyada —
sab BLOCK. Din ki loss seema par band, trade ginati par WAIT.

## 2. Adapter interface (naya broker/exchange jodna ho to)

Har adapter `adapters/base.py` ke `AdapterBase` se banta hai:

```python
class MyAdapter(AdapterBase):
    broker = "mybroker"
    demo_host = "https://demo.example.com"   # sirf demo/testnet host
    live_host = "https://live.example.com"   # pehchan matra, band
    demo_modes = ("demo", "paper")

    @staticmethod
    def build_order_payload(intent): ...     # shudh function, test yogya
    def place_order(self, intent): ...       # guard -> credential jaanch
                                             # -> transport -> result dict
```

Taale anivarya: `LIVE_ENABLED=False`, default Disabled,
`enable_demo()` spasht bulane par hi demo, credential env/KeyVault se,
credential na ho to network call shunya, withdrawal permission ON key
reject, password/OTP/private key kabhi store nahi.

Maujooda adapter: `paper` (virtual), `oanda_practice`, `ig_demo`,
`binance_testnet`, `ctrader_demo` (khaaka, Spotware review pending).

## 3. Engine control (Dashboard/backend → engine)

```python
engine.grant_consent("v1")        # customer ki spasht anumati record
engine.set_auto(True)             # Dashboard ON/OFF
engine.emergency_stop("...")      # Kill Switch: naye order band + khuli band
engine.monitoring()               # balance, exposure, day P&L, position
engine.order_history()            # band order record
engine.pnl_summary()              # P&L saar (virtual note sahit)
engine.trade_logs()               # har kadam ka audit log, secret redacted
```

Mode taala: `paper` India samet; `demo` broker demo token ke baad;
`live` code mein band — `LiveLockedError`. India customer ke liye
demo/live dono band, sirf paper.

## 4. Backend jodne ke bindu (production)

| Hissa | Kahan judega |
|---|---|
| Customer login/dashboard | Backend API `set_auto`, `monitoring`, `order_history` bulayegi |
| Consent screen | `grant_consent/revoke_consent`, terms version record |
| API key jodna | `KeyVault.store_key` (production AES-256-GCM + KMS) |
| Market data feed | `on_price(instrument, price)` har tick/candle close par |
| Strategy/ChatGPT module | `Signal` banakar `on_signal` |
| Alerts | `trade_logs` event par webhook/notification |
| Audit | OrderLog JSONL → database, 5 saal record |

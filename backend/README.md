# Kabir One Bot — Live Auto-Trading Engine

Asal broker-connected live auto-trading software ka core. Sandbox mein
poora test-pass hai; **production live code ke hard gate se band hai**
jab tak: (1) desh VERIFIED, (2) broker ki likhit API/auto-trading
permission, (3) Owner live-activation approval — teeno na milen.
India hard BLOCKED hai. Kenya PENDING hai. Aaj koi desh VERIFIED nahi.

## Modules
- `kabir_one_bot/config.py` — RiskConfig (default Risk 7% / Profit
  target 4%, purana 4%/7% bhi config se), CountryRegistry
  (IN BLOCKED, KE PENDING, baaki OFF), ApprovalRecord, LiveGate
  (teen-taala gate).
- `kabir_one_bot/broker.py` — BrokerAdapter interface (OAuth/API auth
  abstraction, market data, place/modify/cancel, positions, history,
  order status), SandboxAdapter (working in-memory broker),
  LiveBrokerAdapter (gate bina order reject). Withdrawal method hai
  hi nahi; withdrawal scope connect par reject.
- `kabir_one_bot/risk.py` — position sizing: risk budget ÷ SL distance,
  exposure cap, daily-loss/drawdown band, 4% target price.
- `kabir_one_bot/engine.py` — signal→risk→order lifecycle, SL/TP
  auto-exit, duplicate/idempotency, disconnect UNKNOWN + reconcile,
  customer stop, kill switch.
- `kabir_one_bot/store.py` — SQLite schema (customers, consents,
  broker_connections sirf ciphertext, orders, country_approvals,
  audit), pbkdf2 password, Vault fail-closed.
- `kabir_one_bot/dashboard.py` — customer/admin dashboard local
  prototype (stdlib HTTP): Auto ON/OFF, consent, kill, positions,
  history, logs, admin risk settings, live-gate sthiti.

- `kabir_one_bot/customer_flow.py` — customer-facing LIVE-READY
  flow: registration/login, country check (IN BLOCKED, KE PENDING
  waitlist), broker connect (withdrawal reject), consent,
  dashboard (existing DashboardService reuse), sandbox demo trade,
  waitlist capture, flow page HTML.

## Chalao
```
python3 demo_sandbox.py
python3 proof_customer_flow.py   # Kabir proof HTML/PNG/TXT
python3 -m unittest discover -s tests -v
```
Purana backend (`../integrations/`, 21 module + adapters) aur Phase 1
sandbox/affiliate (`../phase1-13dec/`) reuse/design-aadhaar hain;
ye package unhe chhuta nahi, duplicate nahi banata.

## Suraksha niyam
Customer paisa uske apne broker account mein. API keys/tokens code,
log ya chat mein nahi — sirf vault ciphertext + key_id. Consent bina
Auto ON nahi. Customer kabhi bhi rok sakta hai. Profit target setting
hai, guarantee kabhi nahi.

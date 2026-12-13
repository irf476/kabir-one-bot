# Kabir One Bot — Broker Integration (Demo/Sandbox)

**Sthiti / Status: LIVE ORDER BAND HAI. Live trading is DISABLED in code.**
Ye module 12 Dec 2026 report (`kabir-one-bot-live-auto-trading-report-12dec.md`)
ke "pehla asal integration raasta demo se" kadam par bana hai. Koi account,
koi key, koi kharcha, koi live order nahi hua. Nakli integration nahi hai:
jo band hai woh saaf Disabled dikhta hai.

*This is a demo/sandbox integration layer. No live order can be placed:
live mode raises an error in code, adapters start Disabled, and without
demo credentials in environment variables no network call is made at all.*

---

## Kya bana / What was built

```
integrations/
  core.py                  Safety layer (sab gate)
  adapters/
    base.py                Taala: LIVE_ENABLED=False, default Disabled
    oanda_practice.py      OANDA v20 practice host (api-fxpractice)
    ig_demo.py             IG demo host (demo-api.ig.com)
    binance_testnet.py     Binance testnet (testnet.binance.vision), HMAC sign
  tests/test_integrations.py   40 unit/mock test, bina account/key/network
  TEST-OUTPUT.txt          Test saboot (40 PASS / 0 FAIL)
```

### core.py — chhah gate, ek kram
Har order is kram se guzarta hai; koi gate roke to adapter tak baat nahi
jati, aur har kadam log mein likhta hai:
`GeoBlock → ConsentGate → KillSwitch → RiskGuard → Adapter → OrderLog`

1. **ConsentGate** — customer ki spasht, record ki hui anumati bina order
   BLOCK. Consent broker + mode ke hisaab se alag hai: demo ki haan live
   ki haan nahi. Customer kabhi bhi revoke kar sakta hai; expiry bhi hai.
2. **RiskGuard** — Kabir discipline: per-trade risk max **4%**, capital
   use choice **15% ya 25%** (teesri value reject), kul exposure hard cap
   **25%**, max daily loss (default 8%, badla ja sakta hai) par din band,
   din mein 4/8 trade seema par **WAIT**, aur **stop-loss bina order BLOCK**.
   Limit se bahar = BLOCK/WAIT, zabardasti nahi.
3. **KillSwitch** — ek click mein sab naye order band (global ya ek
   customer ke liye). Release bhi spasht action se hi hoga.
4. **OrderLog** — har intent, gate decision, adapter result aur error ka
   append-only record (memory + chaaho to JSONL file). Secret jaise shabd
   (token/key/password/signature...) apne aap `***REDACTED***` ho jate hain.
5. **GeoBlock** — restricted suchi har mode mein band: **Iran, North Korea,
   Cuba, Russia, Belarus, Belgium + Crimea, Donetsk, Luhansk**.
   **India forex/CFD live band** (paper/education chalu). **Approval bina
   har desh LIVE ke liye Disabled default hai** — `approved_live_countries`
   suchi aaj khaali hai, kyunki koi desh READY FOR LIVE nahi hai (report §3).
   Demo/paper/testnet restricted suchi ke bahar chal sakta hai taaki
   testing asli paise bina ho.
6. **KeyVault** — key suraksha design + demo implementation:
   - Production design: envelope encryption, har customer key alag DEK se
     **AES-256-GCM**, DEK cloud **KMS/HSM** master key se band; key sirf
     order ke pal memory mein khulti hai, log/screen par kabhi nahi;
     customer kabhi bhi key radd kar sakta hai; IP whitelist jahan
     uplabdh wahan anivarya; paisa hamesha customer ke broker/exchange mein.
   - **Withdrawal permission hamesha BAND** — ON mili to key reject.
   - **Password / OTP / private key / seed phrase kabhi store nahi** —
     ye fields vault mein ghusne hi nahi diye jate.
   - Demo cipher standard-library HMAC-stream + encrypt-then-MAC hai
     (tamper pakda jata hai), taaki test bina package install chalein.
     **Production mein AES-256-GCM + KMS anivarya hai** — demo cipher
     live ke liye nahi hai.

### Adapters — official API anusaar, demo host par taala
Har adapter: default **DISABLED**; `enable_demo()` spasht bulane par hi
demo order ki koshish; credentials sirf env se; credential na ho to
**network call hi nahi**; `mode="live"` maango to `LiveLockedError`.
Live host code mein sirf pehchan-constant hai — `host` hamesha demo host
deta hai, live URL ban hi nahi sakta.

| Adapter | Official API | Demo host | Env credentials |
|---|---|---|---|
| OANDA | v20 REST, `POST /v3/accounts/{id}/orders`, Bearer token | `api-fxpractice.oanda.com` | `OANDA_PRACTICE_TOKEN`, `OANDA_PRACTICE_ACCOUNT_ID` |
| IG | REST, `POST /session` → CST + X-SECURITY-TOKEN, `POST /positions/otc` | `demo-api.ig.com/gateway/deal` | `IG_DEMO_API_KEY` (+ session tokens) |
| Binance | Spot REST signed, HMAC-SHA256, `POST /api/v3/order` | `testnet.binance.vision` | `BINANCE_TESTNET_API_KEY`, `BINANCE_TESTNET_API_SECRET` |

- OANDA payload: UP = positive units, DOWN = negative units,
  `stopLossOnFill` / `takeProfitOnFill` order ke saath.
- IG payload: epic, direction, size, MARKET, stopLevel/limitLevel.
  Password sirf session banane ke pal istemal hota hai, store nahi hota
  (test se saboot hai).
- Binance: query string par HMAC-SHA256 signature (fixed vector test),
  `verify_permissions()` withdrawal-ON key ko reject karta hai. Spot par
  DOWN = maujooda holding bechna; short/margin is adapter mein hai hi nahi.

---

## Test — kya pass hua / Test results

**40 PASS / 0 FAIL** (12 Dec 2026, Python 3.12, mock transport — koi
account/key/network nahi). Poora saboot: `TEST-OUTPUT.txt`.
Do baar chalaya gaya: seedha script aur `unittest discover`, dono OK.

Chalane ka tareeka (`files/` folder se):
```
python3 integrations/tests/test_integrations.py
```

Saboot hue niyam: consent bina order ruka aur adapter tak gaya hi nahi ·
demo consent live consent nahi · revoke par block · 4% risk / 15% capital /
25% kul cap / daily loss / bina-SL par BLOCK · trade-limit par WAIT ·
kill switch band-phir-release · restricted desh-region har mode band ·
India forex live band, paper chalu · approval bina sab desh live Disabled ·
teeno adapter ke payload sahi · Binance sign fixed vector sahi ·
withdrawal-ON key reject · default Disabled par network call shunya ·
mock transport sirf demo/testnet host par gaya, live host kabhi nahi ·
live mode par `LiveLockedError` · KeyVault roundtrip + tamper pakad +
password/OTP/private-key reject · log mein secret redacted.

**Jo test NAHI hua (sach):** asal demo account par order — uske liye
Kabir ki haan ke baad demo account/token lagega (kharcha nahi). Mock
transport official API ke payload/host/sign ki jaanch karta hai, broker
ke asal jawab ki nahi.

---

## Kya Disabled hai aur kyun / What is Disabled and why

| Cheez | Sthiti | Kaaran |
|---|---|---|
| Live order (har broker, har desh) | **DISABLED, code mein taala** | Koi desh READY nahi; licence/partner/approval saboot nahi (report §3) |
| India forex/CFD live | **DISABLED** | RBI/FEMA seema; paper/education only (report §1.4) |
| Restricted desh/region | **DISABLED har mode** | Sanctions / distribution pratibandh (report §3) |
| Teeno adapter (default) | **DISABLED** | `enable_demo()` + demo credential bina network nahi |
| APPROVAL REQUIRED 12 broker | **Integration nahi bana** | Spotware review / app review / onboarding pehle (report §2) |
| API NOT AVAILABLE 11 broker | **Integration sambhav nahi** | Public retail API hi nahi; sirf MT EA / link (XM samet) |
| Withdrawal permission | **Hamesha BAND** | Suraksha niyam; ON key reject hoti hai |

---

## READY 18 ka integration kram / Integration order for the 18 READY APIs

READY ka matlab: official API maujood hai. Hamari integration abhi sirf
pehle 3 ki bani hai (demo). Kram testnet/demo uplabdhata ke hisaab se hai —
jahan sandbox hai wahan pehle, jahan testing seedha live par hogi wahan
sabse baad aur sabse zyada savdhani se.

**Forex (3):**
1. **OANDA** — practice adapter bana, mock test pass. Agla: demo token se asal practice order test (Kabir ki haan par).
2. **IG** — demo adapter bana, mock test pass. Agla: demo key/session se asal demo order test.
3. **Deriv** — Options API (spot forex nahi); app registration + PAT trade scope ke baad demo endpoint adapter.

**Crypto (15):**
4. **Binance** — testnet adapter bana, mock test pass. Agla: testnet key se asal testnet order.
5. **Bybit** — testnet/demo hai; V5 HMAC adapter agla.
6. **OKX** — demo key + simulated header; adapter uske baad.
7. **Gate.io** — TestNet host alag.
8. **BingX** — Demo VST host alag.
9. **Crypto.com Exchange** — UAT sandbox alag.
10. **Deribit** — test environment alag (USA/Canada/Japan/UK retail restricted note).
11. **Gemini** — sandbox alag account.
12. **Kraken** — derivatives demo alag; spot sandbox nahi, savdhani.
13. **KuCoin** — sandbox band, order-test endpoint hai.
14. **Bitget** — demo key + paptrading header.
15. **MEXC** — sandbox nahi, testing seedha live = jokhim, sabse baad.
16. **HTX** — sandbox verify nahi, sabse baad.
17. **Bitfinex** — paper verify nahi, sabse baad.
18. **Bitstamp** — sandbox verify nahi, sabse baad.

Har naye adapter par wahi taale lagenge: default Disabled, demo host
pehle, withdrawal band jaanch, core ke chhah gate ke peeche, mock test
pehle — phir demo account test. Ek adapter bhi seedha live nahi jayega.

---

## XM EA sthiti / XM EA status

XM ka public retail API nahi hai (API NOT AVAILABLE, report §2.1) —
automation ka official raasta customer ke MT5 par Expert Advisor hai.
`../xm-mt5/` mein **DisciplineGuard EA + SignalEngine** demo-only files
hain: `InpLiveTradingEnabled=false`, risk 4%, objective 7%, capital
15/25%, din mein 4 trade; SignalEngine sirf closed candle par
UP/DOWN LEVEL ya WAIT record deta hai, order lagata hi nahi.
**Compile + demo test Kabir ke PC par pending hai** (README-HINDI-TEST-PLAN
mein steps). Customer ka MT password maangne wala koi bridge official
nahi hai — istemal nahi hoga.

---

## Live ke liye anivarya kadam / Mandatory steps before any live

1. **Desh chunein + likhit kanooni raay** — ek desh, local vakil/licensed
   partner; bina iske `approved_live_countries` khaali rahega.
2. **India raasta alag**: white-box/black-box faisla, exchange empanelment,
   Algo ID, SEBI-registered broker partner (report §1.5). Offshore
   forex/CFD India resident ke liye kabhi nahi.
3. **Broker approval**: jahan chahiye wahan app review / partner
   onboarding (cTrader Spotware, Saxo, IB, CMC, Swissquote aadi).
4. **Demo saboot**: teeno adapter ka asal demo/testnet order jeevan-chakra
   (order, SL/objective trigger, reject, network tootna, duplicate rok,
   rate-limit) demo account par pass.
5. **Suraksha**: KeyVault production roop (AES-256-GCM + KMS/HSM),
   withdrawal-band jaanch asal endpoint se, IP whitelist, penetration
   test, backup/restore, incident prakriya, 5-saal audit log.
6. **Customer consent screen** asal product mein: spasht anumati, risk
   disclosure, ek-click OFF/kill switch, order history dashboard.
7. **Kabir ki antim likhit haan** — tab jaakar code ka taala
   (`LIVE_ENABLED` + live mode rok) ek alag, review kiye hue badlaav se
   khulega, sirf anumati wale desh/broker ke liye. Tab tak live order ka
   paisa kisi se nahi liya jayega.

*Taiyaar: 12 Dec 2026. Demo/sandbox code hai; live order band hai.*

---

## Auto Engine v1 (12 Dec 2026, Kabir final plan)

`auto_engine.py` — Signal (UP/DOWN/WAIT) se position sizing (Risk 4%,
Objective 7%), gate kram, order lifecycle (fill, SL hit, target hit,
manual OFF, kill switch), P&L, history, monitoring. Paper/Demo/Live
alag taala; India sirf paper; live `LiveLockedError` se band.
`adapters/ctrader_demo.py` khaaka (Spotware review pending),
`INTERFACE.md` ChatGPT/strategy module ka integration point.
Paper saboot: `paper_proof.py` → `PAPER-PROOF-OUTPUT.txt`
(₹10 lakh virtual, target +₹70,000, SL −₹40,000, WAIT par order nahi,
kill switch band). Test kul 55 PASS (40 purane + 15 naye).
Demo broker order account-owner token ke baad hoga; live approval bina band.

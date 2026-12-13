# Risk Engine Majbooti — 14va Module Report (12 Dec 2026)

Kabir One Bot coding ka chaudahva module: review khaamiyon ka sudhaar.
Koi network, secret, asal order ya LIVE nahi. Paper/mock hi chala.
Standard library only.

## Files

- `risk_engine.py` (naya, 174 line) — `RiskEngine.evaluate()` ek jagah
  poora pre-order faisla: LIVE DISABLED, Auto OFF, consent, kill,
  duplicate `client_order_id`, market snapshot, phir RiskGuard.
  `verify_close_result()` / `close_position_verified()` — kill par
  position band hone ka saboot jaanch.
- `core.py` (700 line) — `RiskGuard` sakht, `OrderIntent` mein
  entry/objective rakam/client_order_id/contract/lot/tick,
  `OrderPipeline` mein duplicate rok + snapshot jaanch + Auto gate,
  `GeoBlock` mein LIVE taala (approval set bhi nahi kholta),
  `KillSwitch.is_engaged()`.
- `market_data.py` (255 line) — `MarketSnapshot` +
  `check_market_snapshot()`: freshness (default seema 15 second),
  future-dated, source, verified, instrument, contract id, expiry,
  lot/tick jaanch. Koi network call is hisse mein nahi.
- `auto_engine.py` (571 line) — Signal mein client_order_id/contract/
  lot/tick/snapshot; sizing mein lot floor + tick golai ke baad
  quantity ghata kar seema ke andar; `on_signal` snapshot bina/stale
  par BLOCK; `PaperAdapter.close_position()` verified jawab;
  `emergency_stop()` adapter-close verify ke bina position band
  nahi maanta.
- `backend.py` (284 line) — `/signal` par market snapshot sirf
  `server_context` se (server market-data seva); client body ka
  snapshot/verified daava maanya nahi.
- `tests/test_risk_engine.py` (naya, 375 line, 37 test).
- Purane lawful fixtures (`test_auto_engine.py`, `test_phase1_paper.py`,
  `test_subscription_backend.py`, `paper_proof.py`) fresh mock paper
  snapshot ke saath chalaye gaye — assertion kamzor nahi hui;
  subscription script ki signal check ab seedha `FILLED_PAPER` maangti hai.

## Bandhe niyam (sab code mein, test se sabit)

- Per-trade risk 4%: ghoshit rakam aur entry/SL doori se nikla asal
  risk, dono seema ke andar. Ghoshit risk asal se kam dikhana BLOCK.
- Objective 7%: rakam seema ke andar, objective lazmi, sahi disha
  mein (UP par entry se upar, DOWN par neeche). Parameter hai,
  guaranteed profit nahi.
- Stop-loss lazmi aur sahi disha mein; bina SL order BLOCK.
- Capital use choice 15% ya 25% (20% jaisi beech ki choice reject),
  kul exposure cap 25% — khuli position + naya order milakar.
- Daily-loss stop: din ka nuksaan 8% seema chhoote hi naye order
  din bhar BLOCK. Constructor se seemaen 4/7/25/8 se upar rakhi hi
  nahi ja sakti.
- NaN/inf/galat number (quantity, notional, balance, keematein)
  BLOCK — tulna jhoothi karke seema paar karne ka raasta band.
- Auto OFF -> BLOCK. Consent missing/radd -> BLOCK (Auto dobara ON
  karne par bhi). Kill switch laga ho -> BLOCK.
- Duplicate `client_order_id` -> BLOCK, adapter tak baat nahi;
  pehla faisla BLOCK raha ho tab bhi wahi id dobara nahi chalegi.
  Engine raaste par id lazmi hai; engine khud har order ko alag id
  deta hai jab signal mein id na ho.
- Market snapshot: missing, stale (15s se purana), future-dated,
  unverified, source bina, galat instrument, galat/missing contract
  id, guzri expiry — sab BLOCK. Snapshot keemat aur entry keemat
  mein 2% se zyada antar bhi BLOCK.
- Lot size: quantity lot ka gunaank lazmi; sizing quantity ko neeche
  gol karta hai; ek lot bhi seema mein na aaye to BLOCK. Tick size:
  keematein tick par lazmi; golai ke baad quantity ghata kar risk/
  objective seema ke andar rakha jata hai.
- Kill switch: naye order turant band; khuli position adapter ke
  `close_position` se band karne ki koshish, aur band tabhi maani
  jayegi jab jawab mein sahi order_id + `verified=True` + verified
  status ho. Verify na ho (galat id, verified=False, close raasta
  hi na ho, adapter error) to position khuli rahegi,
  `CLOSE_UNVERIFIED` record hoga, naye order phir bhi band rahenge.
- LIVE har raaste par DISABLED: AutoEngine live mode par
  LiveLockedError, RiskEngine live intent par DISABLED, GeoBlock
  approved-country set ke saath bhi DISABLED, adapter base ka
  LIVE_ENABLED taala barkarar. Paper/mock/demo hi chalega.

## Test asal number

- Naye: **37 PASS / 0 FAIL** (`tests/test_risk_engine.py`).
- Poora suite: **498 chale, 497 PASS, 1 ERROR** — wohi purana loader
  ERROR (`test_subscription_backend` script-style hai; seedha chalane
  par **29 PASS / 0 FAIL**), alag likha hai.
- Baseline 461 tha; 37 naye jude, koi purana test toota nahi.
- Paper proof script fresh snapshot ke saath chala: 3 paper trade,
  kill par 1 band, kul virtual P&L +30,000 (virtual paisa, asal nahi).

## Sachchai / seemaen

- Snapshot asal feed se abhi juda nahi hai: server market-data seva
  ko `server_context` mein fresh verified snapshot dena hoga; tab tak
  backend signal raasta snapshot bina BLOCK rahega (fail closed).
- Demo adapters (OANDA/IG/Binance/cTrader) ke paas abhi
  `close_position` raasta nahi hai — kill par unki position
  CLOSE_UNVERIFIED rahegi, band maani nahi jayegi. Asal close raasta
  account-owner demo token + broker API saboot ke baad banege.
- Seedhi `OrderPipeline.submit` call par `client_order_id` na diya
  jaye to dedupe lagu nahi hota (purani call compatibility); engine
  aur backend raaste par id hamesha jaati hai. Seedha adapter
  `place_order` pipeline ko bypass kar sakta hai — demo/paper only,
  LIVE wahan bhi taala hai; production mein adapter sirf pipeline
  se hi bulaya jayega, ye bandish server phase mein pakki hogi.
- Asal customer/order/revenue abhi 0 hai; ye sab mock/paper saboot hai.

## Agla kadam

ChatGPT Step 109 ka module usi kram mein; saath mein demo adapter
close-position raaste aur server market-data snapshot seva ka jod,
Kabir ke haath ke login/OTP aur broker likhit manzoori ke baad hi.

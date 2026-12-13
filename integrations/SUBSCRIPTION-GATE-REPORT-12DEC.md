# Subscription Country Gate — Coding Report (12 Dec 2026, raat)

Teesra module: `country_access.py` gate (22 test) + `backend.py` gate
(10 test) ke baad ab gate `SubscriptionService` ke andar bhi hai.

## Kya kiya

### 1. Service ke andar country gate (`subscription.py`)
- `SubscriptionService(log=None, country_gate=None)` — default gate
  asal haalat hai: permitted country list khali, approval record 0
  (DENY_UNTIL_APPROVED). Backend apna wahi gate service ko deta hai,
  taaki backend raasta aur seedhi service call par ek hi niyam lage.
- `activate(..., country="", country_source="client_claim",
  ip_country=None, residence_country=None, billing_country=None)` —
  activation se pehle `BOT + PAYMENT` gate jaanch lazmi hai:
  - BOT+India: seedhi call par bhi BLOCK (server record par bhi).
  - Country sirf server/KYC record source se; `client_claim` BLOCK,
    country na diya to bhi BLOCK, unknown country BLOCK.
  - Location mismatch (IP/residence/billing alag): WAIT, manual review.
  - Default gate par KE samet koi desh ALLOW nahi; permitted list
    sirf asal saboot ke baad constructor se aayegi.
- Gate ke baad purani jaanch barkarar: payment verify, duplicate
  payment id, amount mel. Subscription record aur log mein
  country + country_source save hota hai; `status()` mein country,
  source aur `live_status: DISABLED` aata hai.
- `auto_gate("live")` hamesha DISABLED — plan ke modes mein "live"
  likha hona anumati nahi hai; broker likhit manzoori + legal +
  owner approval bina LIVE kabhi nahi khulega.

### 2. india_paper_30d public list se bahar, BLOCK label ke saath
- Plan record purane hisaab ke liye barkarar hai (Rs235 base /
  Rs141, 30 din), lekin `"public": False, "status": "BLOCKED"` aur
  saaf `block_reason` hai: Bot India band hai jab tak permission aur
  broker ki likhit manzoori na mile.
- Plan khud band hai: permitted desh (mock KE) se bhi activation
  BLOCK. Purana record/test daam (Rs141) ab bhi verify hota hai.
- `public_plans()` sirf bikri yogya plan deta hai;
  `blocked_plans()` band plan ko BLOCK label + reason ke saath deta
  hai. Backend `GET /plans` ab public suchi
  (bot_15d/1m/3m/6m/12m) + alag `blocked_plans` deta hai,
  `live_status: DISABLED` barkarar.

### 3. Backend jod (`backend.py`, `country_access.py`)
- Backend activation par country/source sirf gate ke server/KYC
  record se service ko jata hai, body se kabhi nahi; service gate
  dobara jaanchta hai (do parat suraksha).
- `AccessDecision` mein `source` field joda taaki record ka source
  aage ja sake; purane faisle nahi badle.

Koi network call, secret, asal payment ya LIVE enable nahi.
Standard library only. `verified=True` tests mein sirf mock record hai.

## Purane tests ka update (saaf hisaab)
- `test_subscription_backend.py` (script): India Paper activation
  wale check naye niyam par — seedhi india call BLOCK, Bot-India
  BLOCK, activation flow mock-permitted KE + KYC record par.
  Script checks 27 se badhkar 29 hue.
- `test_phase1_paper.py`: /plans suchi se india_paper_30d hata,
  blocked_plans BLOCK label assert joda. Daam record (Rs141) test
  barkarar hai.
Assertion kamzor ek bhi nahi hua; niyam sakht hua hai.

## Test result (asal number, do baar verify)
- Naye test `tests/test_subscription_country_gate.py`:
  **16 PASS / 0 FAIL** (seedhi india call block, permitted desh se
  bhi india plan block, Bot-India server-record block, client_claim
  block, bina-country block, unknown block, default gate par KE
  block, mismatch WAIT, KE KYC activation allow + record, verify/
  duplicate/amount jaanch barkarar, LIVE auto_gate DISABLED, plan
  record barkarar BLOCKED, public list mein india nahi, blocked
  label+reason, /plans endpoint, backend KE activation).
- Gate files dobara ek saath (subscription gate + country_access +
  backend gate + phase1): **53 ran, OK**.
- Poora suite (`python3 -m unittest discover -s integrations/tests`):
  **141 ran, 140 PASS, 1 ERROR** + script checks **29 PASS / 0 FAIL**.
  Wo 1 ERROR purana loader error hai, is kaam se nahi aaya:
  `test_subscription_backend.py` script-style file hai jo import par
  `sys.exit(0)` karti hai; usi file ke apne 29 check PASS hain.
  Naya fail ek bhi nahi (pichla hisaab 125 ran / 124 PASS tha,
  +16 naye test = 141 / 140).

## Agla coding kadam
Auth/consent service layer mein bhi wahi gate (seedhi AuthService
call par Bot-India registration band) — phir PWA manifest/service
worker asal code mein.

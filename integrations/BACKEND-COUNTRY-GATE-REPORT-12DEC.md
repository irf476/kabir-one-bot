# Backend Country Gate — Coding Report (12 Dec 2026, raat)

## Kya kiya
`country_access.py` gate ab `backend.py` ke asal request raaston par
lagta hai, sirf kagaz par nahi:

- `Backend(country_gate=None, default_product="BOT")` — default gate
  asal haalat hai (permitted list khali, approval record 0).
- `dispatch(method, path, body, server_context=None)` — product aur
  country sirf `server_context` (server/KYC record) ya registration
  par save hue server record (`customer_access`) se aate hain. Body
  mein client ka bataya country/product/source kabhi maanya nahi;
  server record na ho to source `client_claim` = BLOCK. Server record
  IN ho aur body KE bole, to server jeetega.
- Gate lage raaste: `POST /auth/register` (registration),
  `POST /consent` grant (onboarding), `POST /subscription/activate`
  (payment; saare plan BOT product maane jate hain, isiliye KGF-IN
  customer bhi India Paper plan nahi le sakta), `POST /auto/toggle`
  ON (trading_paper), `POST /signal` (trading_paper, mode=live par
  trading_live).
- BOT+India: har gated raaste par 403 BLOCK. Unknown country: BLOCK.
  LIVE signal: 403 DISABLED — broker + legal + owner approval bina
  LIVE kabhi nahi khulta. Jawab mein `gate_status`, product, country,
  action, reason aur `live_status: DISABLED` aata hai.
- KGF/HUB India registration pehle jaisa ALLOW (201).
- Safety raaste hamesha khule: consent revoke, Auto OFF, Kill Switch.
  Login/dashboard/record/monitoring jaise read raaste pehle jaise.
- Engine ka country ab body se nahi, registration server record se
  aata hai.

Koi network call, secret, asal payment ya LIVE enable nahi.
Standard library only. `verified=True` tests mein sirf mock record hai.

## Purane tests ka update (saaf hisaab)
Purane test Bot-India Paper raaste par the, jo ab kanoonan band hai.
Assertion kamzor kiye bina unhe naye raaste par le gaya:
- `test_auth_dashboard.py`: auth flow KGF-India server record par;
  subscription flow Bot-KE (mock permitted gate) + bot_15d par.
- `test_phase1_paper.py`: customer flow Bot-KE mock permitted par;
  India Paper activation ki jagah bot_15d.
- `test_subscription_backend.py` (script): backend hissa Bot-KE mock
  permitted + pehle registration, phir bot_15d activation. Script
  checks ab bhi 27.

Note: `SubscriptionService.activate` ko seedha (backend ke bina) call
karne par gate nahi lagta — gate backend raaste par hai. Service
layer mein bhi gate lagana agla kadam hai (neeche).

## Test result (asal number, do baar verify)
- Naye test `tests/test_backend_country_gate.py`: **10 PASS / 0 FAIL**
  (Bot-IN registration block, Bot-IN payment block, unknown country
  block, client_claim block + body country ignore, KGF/HUB India
  pehle jaisa, KGF customer ko Bot-India plan block, Bot-KE permitted
  poora raasta, default gate par KE bhi block, LIVE signal DISABLED,
  safety raaste khule).
- Gate + auth + phase1 dobara: **41 ran, OK**.
- Poora suite (`python3 -m unittest discover -s integrations/tests`):
  **125 ran, 124 PASS, 1 ERROR** + script checks **27 PASS / 0 FAIL**.
  Wo 1 ERROR purana loader error hai, is kaam se nahi aaya:
  `test_subscription_backend.py` script-style file hai jo import par
  `sys.exit(0)` karti hai; usi file ke apne 27 check PASS hain.
  Naya fail ek bhi nahi (pichla hisaab 115 ran / 114 PASS tha, +10
  naye test = 125 / 124).

## Agla coding kadam
SubscriptionService ke andar bhi country gate lagana (seedhi call par
bhi Bot-India activation band) aur `india_paper_30d` plan ko /plans
suchi se hatana ya BLOCK label ke saath dikhana — Kabir ki haan ke baad.

# Adapter Suraksha Sudhaar — 15va Module Report (12 Dec 2026)

Kabir One Bot coding ka pandrahva module: review khaamiyon ka sudhaar
(adapter base + demo adapters). Koi asal network, secret, order ya
LIVE nahi chala — sirf mock transport test. Standard library only.

## Files

- `adapters/base.py` (491 line) — naya transport contract
  `TransportResponse(status, body, headers)`, `request_raw()`
  (signed/raw request khaaka), response size seema, surakshit JSON
  parse, `sanitize()` (secret/raw error redact), adhikaar se demo
  enable, withdrawal-OFF saboot record, teen-sthiti order result.
  Purana `urllib.error` import khaami bhi theek hui.
- `adapters/oanda_practice.py` (90 line) — create/fill/reject
  transaction se accepted/filled/protected alag saboot.
- `adapters/ig_demo.py` (146 line) — session tokens headers contract
  se (CST/X-SECURITY-TOKEN), token na mile to SESSION daava nahi;
  dealReference sirf accepted, confirmation par hi filled;
  `forceOpen` ab False (risk bypass band).
- `adapters/binance_testnet.py` (128 line) — signed request
  `request_raw` raaste se, signature/secret result mein kabhi nahi;
  NEW sirf accepted, FILLED + executedQty par hi filled; spot
  market par protection daava kabhi nahi (`protection_required`).
- `adapters/ctrader_demo.py` (69 line) — intent guard joda; asal
  Protobuf transport ab bhi joda nahi, order bheja nahi jata.
- `adapters/dhan_india.py` (242 line) / `adapters/coindcx_india.py`
  (190 line) — wahi surakshit `_request` raasta, sanitized jawab,
  accepted/filled/protected alag. India mock-only taala barkarar:
  mock transport bina asal network order band hi rahega.
- `core.py` (721 line) — `check_withdrawal_disabled()` sakht:
  spasht OFF saboot par hi ALLOW, saboot na mile to WAIT
  (verified nahi), ON/aspasht par BLOCK. KeyVault ab saboot bina
  key store nahi karta.
- `auto_engine.py` (575 line) — PaperAdapter virtual hai isliye
  adhikaar-record wala taala uspar nahi (network ja hi nahi
  sakta); paper result mein accepted/filled/protected fields jude.
- `tests/test_adapter_security.py` (naya, 445 line, 39 test).
- `tests/test_integrations.py` — do purane KeyVault fixture
  withdrawal-OFF saboot ke saath chalaye gaye; assertion kamzor
  nahi hui.

## Bandhe niyam (sab code mein, test se sabit)

- **Transport contract:** status + body + headers. IG session
  tokens headers se aate hain; purana `_headers` mock jod bhi
  maanya hai. Unknown aakaar, galat HTTP status, non-object body
  — sab TransportError, success kabhi nahi.
- **Response seema:** 256 KB se bada jawab (asal read par bhi,
  mock body par bhi) = `response_too_large`, sthiti UNKNOWN.
  Galat JSON = `invalid_json`. Timeout/network/transport galti =
  UNKNOWN + `requires_reconciliation`. Raw exception, URL,
  signature ya secret result/log mein kabhi nahi — `sanitize()`
  secret key, Bearer, `signature=`/`token=` jaisi value aur
  diye gaye secret shabd redact karta hai, lambi string kaat-ta hai.
- **Teen sthiti alag:** `accepted` (broker saboot: OANDA create/fill
  id, IG dealReference/dealId, Binance orderId + NEW/FILLED sthiti),
  `filled` (OANDA fill transaction, IG deal confirmation ACCEPTED,
  Binance FILLED + executedQty > 0), `protected` (fill ke saath
  SL/objective leg ka spasht saboot). SENT tabhi jab accepted
  saboot ho; HTTP 2xx par khaali/unknown jawab = UNKNOWN, SENT
  nahi. HTTP error = ERROR/REJECTED. Binance spot aur CoinDCX par
  protection daava kabhi nahi — alag protective order verify
  hone par hi protected mana jayega.
- **Credential bina network nahi:** token/key/session env mein na
  ho to DISABLED, transport call hi nahi hoti (test mein calls
  khaali sabit).
- **Demo enable sirf adhikaar se:** asal (urllib) transport par
  OWNER/ADMIN/DEVELOPER role + approval ref lazmi; SUPPORT/
  AUDITOR/CUSTOMER har haal mein BLOCK. Mock/paper par spasht
  enable call hi adhikaar-kadam hai (asal paisa/network nahi),
  galat role wahan bhi BLOCK. Paper virtual aur India mock-only
  adapter par network order code se band hai, isliye wahan
  approval record lazmi nahi rakha gaya.
- **Withdrawal key reject:** permission saboot record hota hai
  (`set_permissions`/`verify_key_permissions`). Withdrawal ON ya
  aspasht mile to adapter turant band, order network tak nahi
  jata. Saboot na mile to `permission_verified=False` saaf
  dikhta hai aur asal transport par order band rahega. KeyVault
  bhi saboot bina key store nahi karta.
- **Seedha adapter call bhi niyam nahi todega:** live intent,
  galat broker/mode, NaN quantity, stop-loss bina — sab BLOCK,
  network call nahi.
- **LIVE dono par BLOCK:** adapter `mode="live"` par
  LiveLockedError, LIVE_ENABLED taala barkarar, backend `/signal`
  live par 403 DISABLED (test se sabit). Bot India bandish aur
  country gate pehle jaise hi hain; ye module unhe chhoota nahi.

## Test asal number

- Naye: **39 PASS / 0 FAIL** (`tests/test_adapter_security.py`).
- Poora suite: **537 chale, 536 PASS, 1 ERROR** — wohi purana
  loader ERROR (`test_subscription_backend` script-style hai;
  seedha chalane par **29 PASS / 0 FAIL**), alag likha hai.
- Baseline 498 tha; 39 naye jude, koi purana test toota nahi.

## Sachchai / seemaen

- Asal broker demo account/token se koi test nahi hua — sab mock
  jawab hain. OANDA/IG/Binance ke asal jawab aakaar account-owner
  demo token milne par hi verify honge; tab tak accepted/filled/
  protected saboot ke niyam code mein bandhe hain, asal saboot 0 hai.
- IG deal confirmation aur Binance protective (OCO/SL) order ka
  asal raasta abhi bana nahi — isiliye `confirmation_required` /
  `protection_required` saaf dikhta hai, jhootha daava nahi hota.
- cTrader Protobuf transport, Dhan/CoinDCX asal network — sab
  pehle jaise band hain; broker likhit manzoori + Kabir ke haath
  ke login/OTP ke baad hi khulenge.
- Asal customer/order/revenue abhi 0 hai; ye mock saboot hai.

## Agla kadam

ChatGPT Step 109 ka module usi kram mein; saath mein IG deal
confirmation + Binance protective order raasta, account-owner
demo token aur broker likhit manzoori ke baad hi.

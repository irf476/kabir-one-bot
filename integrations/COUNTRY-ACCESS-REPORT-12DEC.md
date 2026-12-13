# Country Access Gate — Coding Report (12 Dec 2026, raat)

## Kya banaya
- `country_access.py` (naya module): DENY_UNTIL_APPROVED country-product
  access gate. Products KGF / HUB / BOT alag-alag; actions enquiry,
  registration, onboarding, payment, ads, trading_paper, trading_live.
  - BOT + India (IN): har action BLOCK, jab tak legal + owner written
    permission record na ho; approval record ke bina koi raasta nahi.
  - BOT worldwide: sirf verified permitted country list mein enquiry
    ALLOW; list ke bahar BLOCK (DENY_UNTIL_APPROVED).
  - LIVE: hamesha DISABLED, jab tak broker written approval + legal
    approval + owner approval teeno record na hon (aur desh permitted
    ho). Aadha approval LIVE kabhi nahi kholta.
  - KGF/HUB India: ALLOW (applicable rules note ke saath); worldwide
    country-review pending par WAIT, review poora desh ALLOW.
  - Unknown/unverified country (ISO suchi ke bahar): BLOCK.
  - `source` lazmi hai — sirf server_record / kyc_record; client_claim
    BLOCK. Country client ke kehne se kabhi nahi aata.
  - IP/residence/billing mismatch (VPN shaq): manual review WAIT.
  - Har decision ke saath saaf reasons ki list.
  - Default haalat asal hai: permitted list khali, approval record 0 —
    Bot aaj kahin ALLOW nahi, LIVE har jagah DISABLED.
  - core.GeoBlock se duplicate nahi: GeoBlock order-mode jaanchta hai,
    ye gate product x country x action usse pehle jaanchta hai.
- `tests/test_country_access.py`: 22 naye test.

Koi network call, secret, payment ya LIVE enable nahi. Standard
library only.

## Test result (asal number)
- Naye test: **22 PASS / 0 FAIL**
  (`python3 -m unittest integrations.tests.test_country_access`)
- Poora suite (`python3 -m unittest discover -s integrations/tests`):
  **115 ran, 114 PASS, 1 ERROR** + script checks **27 PASS / 0 FAIL**.
  Wo 1 error purana hai, is kaam se nahi aaya: `test_subscription_backend.py`
  script-style file hai jo import par hi `sys.exit(0)` kar deti hai
  (loader use error ginata hai); usi file ke apne 27 check PASS hain.
  Purana kuch toota nahi.

## Agla coding kadam
Is gate ko backend.py ke registration/payment raaston mein jodna
(server/KYC record se country lekar), taaki Bot-India block sirf
module mein nahi, asal request par bhi lage — phir usi par test.

# Auth + RBAC Report — 12 Dec 2026 (chautha module, ChatGPT Step 101)

Secure Login + Role-Based Access asal code mein lag gaya, auth/consent
service layer mein country gate ke saath. Sab in-memory/mock hai:
asal server/database deploy nahi, asal payment nahi, LIVE DISABLED,
koi network/secret nahi, standard library only.

## Kya bana

### `auth.py` (102 → 494 line)
- Roles: OWNER, ADMIN, SUPPORT, DEVELOPER, AUDITOR, CUSTOMER.
  Permission table ek hi jagah saaf code mein hai
  (`ROLE_PERMISSIONS`); jo table mein nahi, woh band.
  - SUPPORT / DEVELOPER: refund, subscription-edit,
    permission-change aur broker LIVE access NAHI.
  - DEVELOPER: customer record bhi nahi; deployment sirf approval
    record (ref) ke saath (`authorize_deployment`).
  - AUDITOR: sirf `*.view` permission — poora read-only.
  - ADMIN: manzoor-shuda roz ke kaam (customer/support, subscription
    view/edit, refund, password reset, reports/audit view);
    permission-change aur broker LIVE NAHI.
  - CUSTOMER: sirf apna dashboard/consent/subscription.
  - Unknown role ya unknown permission hamesha BLOCK.
- LIVE settings (`authorize_live_settings`): sirf OWNER, aur woh bhi
  broker written approval + legal approval + owner approval record
  ke saath, sahi product/country par. Record na ho/adhoora ho/galat
  desh ka ho to OWNER ke liye bhi DISABLED. Non-owner record ke
  saath bhi BLOCK. Asal approval aaj 0 hai, isiliye asal haalat mein
  LIVE settings har kisi ke liye DISABLED hain.
- Public register se sirf CUSTOMER banta hai. Staff account aur role
  badalna sirf OWNER (`permission.change`) kar sakta hai
  (`create_staff_user`, `change_role`); role badalte hi purane
  session radd.
- Country gate service layer ke andar: CUSTOMER ke liye BOT+India
  registration / login-onboarding / consent BLOCK, unknown country
  BLOCK, `client_claim` BLOCK (country sirf server/KYC record se).
  Default register (BOT/IN/client_claim) bhi BLOCK hai
  (DENY_UNTIL_APPROVED). KGF/HUB India server record se pehle jaisa
  ALLOW hai. Purana (legacy) BOT+India customer record ho to login
  aur consent dono BLOCK hote hain.
  - Staff operator (OWNER/ADMIN/SUPPORT/DEVELOPER/AUDITOR) customer
    nahi hain, isiliye unke login par customer country gate nahi
    lagta — warna India se admin panel hi nahi khulta. LIVE settings
    phir bhi approval record bina DISABLED rahti hain.
- Consent service layer mein: `grant_consent` gate ke saath,
  `revoke_consent` safety ke liye hamesha khula, `consent_status`.
- Session security (purana barkarar + naya joda):
  - PBKDF2-HMAC-SHA256, per-user salt, 200k iterations; password
    kabhi plain store/log nahi. Session token ka sirf SHA-256 hash
    store, 12-ghante expiry, logout par turant radd (pehle jaisa).
  - Naya: `reset_password` — sahi current password ya OWNER/ADMIN
    (`password.reset`) se; reset par naya salt/hash aur purane
    saare session radd. `revoke_all_sessions`, `session_info`
    (role + permissions ke saath), login jawab mein role/product.

### `backend.py` (255 → 277 line, wiring)
- Wahi `CountryAccessGate` ab `AuthService` ke andar bhi hai
  (subscription ke baad teesri jagah ek hi niyam).
- `/auth/register` gate ke server/KYC record wala
  product/country/source service ko deta hai, body se kabhi nahi.
- `/consent` grant par auth service layer ka gate bhi jaanchta hai;
  revoke dono jagah hamesha khula hai.

### `tests/test_auth_rbac.py` (naya, 340 line, 31 test)
Role table (support/developer band kaam, auditor read-only, admin
live-nahi, customer sirf apna, unknown BLOCK), LIVE settings gate
(owner bina/adhoora/galat record DISABLED, non-owner BLOCK, mock
teeno record ALLOW), deployment approval, auth country gate
(BOT+India/default/client_claim/unknown BLOCK, KGF/HUB India ALLOW,
mock KE register-login-consent, legacy BOT+India login+consent
BLOCK), staff sirf owner se, role-change par session radd, session
expiry/logout, password reset par purane session radd, plain
password store nahi, backend wiring.

## Test number (asal, 12 Dec raat chalaya gaya)
- Naye test: **31 PASS / 0 FAIL**
  (`python3 -m unittest integrations.tests.test_auth_rbac`)
- Poora suite: **172 test chale, 171 PASS, 1 ERROR**
  (`python3 -m unittest discover -s integrations/tests`)
  - Woh 1 ERROR purana loader ERROR hai, is module se pehle ka:
    `test_subscription_backend` unittest class nahi, script-style
    check hai, isiliye discover use load nahi kar pata. Seedha
    chalane par woh **29 PASS / 0 FAIL** deta hai. Alag se likha
    hai, chhupaya nahi.
- Baseline is module se pehle: 141 test, wahi 1 loader ERROR.
  Matlab 31 naye test jude, koi purana test toota nahi.

## Sachchai / seema
- Ye in-memory khaaka hai; asal server, database, HTTPS, rate-limit,
  2FA/OTP aur asal admin panel abhi deploy nahi hue.
- Mock KE permitted aur mock approval record sirf test ke liye hain;
  asal permitted list khali hai, asal broker/legal/owner approval 0
  hai, LIVE har jagah DISABLED hai.
- Customer ka paisa Bot ke paas nahi aata; broker key/token is
  module mein kabhi nahi aata.

## Agla kadam
Paanchva module: audit log + security monitoring (Step 74/53 wala
hissa) — har role/permission faisla, login, consent aur LIVE-gate
koshish ka record, secret bina.

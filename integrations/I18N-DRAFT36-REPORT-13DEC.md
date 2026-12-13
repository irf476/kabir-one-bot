# I18N Draft 36 Report — 13 Dec 2026

Ndebele, Northern Sotho, Kongo aur Luba-Katanga anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/nd.json` — Ndebele (isiNdebele) draft, 118/118
- `i18n/locales/nso.json` — Northern Sotho (Sesotho sa Leboa) draft, 118/118
- `i18n/locales/kg.json` — Kongo (Kikongo) draft, 118/118
- `i18n/locales/lu.json` — Luba-Katanga (Kiluba) draft, 118/118
- `i18n/languages.json` — nso status planned → draft; nd/kg/lu suchi mein nahi the, nayi entry jodi (kul suchi 150 → 153, RTL 12), sab `live_allowed: false`

## Coverage (asal `check_i18n.py` chalaya, exit 0)
- Bhasha kul: 153 (RTL 12), en strings: 118
- nd 100%, nso 100%, kg 100%, lu 100% — sab draft, live=False
- Kul ab **126 bhasha draft 100%** hain (pichli 122 + nayi 4)
- **PASS: sab jaanch sahi**
- Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar; English se identical sirf brand naam (kg/lu mein kuch takneeki loanword bhi, jaise Email/Support)

## Niyam barkarar
Vaada/guarantee/tip kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka (hamara nahi), withdrawal band, password/OTP kabhi nahi, risk 4% / objective 7% / capital 15–25% ankde en.json jaise. Koi deploy/LIVE nahi hua.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

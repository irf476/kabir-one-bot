# I18N Draft 49 Report — 13 Dec 2026

Ilchamus, Terik, Nandi aur Kipsigis anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/niq.json` — Ilchamus draft, 118/118
- `locales/tec.json` — Terik draft, 118/118
- `locales/naq.json` — Nandi draft, 118/118 (niq2 standard code nahi, isliye nirdharit fallback naq joda)
- `locales/sgc.json` — Kipsigis draft, 118/118
- `languages.json` — niq/tec/naq/sgc nayi entry jodi (kul suchi 199 → 203, RTL 12), sab status draft, `live_allowed: false`

## Coverage (asal check_i18n.py chalaya, exit 0)
- Bhasha kul 203 (RTL 12), en strings 118
- niq 100%, tec 100%, naq 100%, sgc 100% — sab draft, live=False
- Kul ab **178 bhasha draft 100%** hain (pichli 174 + nayi 4)
- **PASS: sab jaanch sahi**
- Key parity alag jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar. Kuch takneeki heading loanword (Password, Objective Level, Risk Level, Email, Payment) English roop mein hain.

## Niyam barkarar
Vaada/guarantee/tip kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka (hamara nahi), withdrawal band + password/OTP kabhi nahi, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam barkarar. Koi deploy/LIVE nahi.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 29 Report — 13 Dec 2026

Bodo, Santali, Kashmiri aur Manipuri anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/brx.json` — Bodo draft (Devanagari), 118/118
- `i18n/locales/sat.json` — Santali draft (Ol Chiki), 118/118
- `i18n/locales/ks.json` — Kashmiri draft (Perso-Arabic, RTL), 118/118
- `i18n/locales/mni.json` — Manipuri draft (Meitei Mayek), 118/118
- `i18n/languages.json` — ks planned → draft; brx/sat/mni suchi mein nahi the, nayi entry jodi (kul suchi 140 → 143, RTL 12), sab status draft, `live_allowed: false`

## Coverage (asal `check_i18n.py` chalaya, exit 0)
- Bhasha kul: 143 (RTL 12), en strings: 118
- brx 100%, sat 100%, ks 100%, mni 100% — sab draft, live=False
- Kul ab **98 bhasha draft 100%** hain (pichli 94 + nayi 4)
- **PASS: sab jaanch sahi**
- Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, English se identical sirf `brand.name`

## Niyam barkarar
Vaada/guarantee/tip kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka (hamara nahi), withdrawal band, password/OTP kabhi nahi, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam barkarar. Koi deploy/LIVE nahi.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

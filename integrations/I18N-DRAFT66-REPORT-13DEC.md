# I18N Draft 66 Report — 13 Dec 2026

Kisi, Manda, Matengo aur Mpoto anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/kiz.json` — Kisi (Kikisi) draft, 118/118
- `i18n/locales/mgs.json` — Manda draft, 118/118
- `i18n/locales/mgv.json` — Matengo draft, 118/118
- `i18n/locales/mpa.json` — Mpoto draft, 118/118
- `i18n/languages.json` — kiz/mgs/mgv/mpa nayi entry jodi (kul suchi 267 → 271, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 271. Manda/Matengo/Mpoto ke native naam abhi plain naam rakhe hain, native review mein pakka karna hai.

## Coverage (asal `check_i18n.py` chalaya, exit 0)
- Bhasha kul 271 (RTL 12), en strings 118
- kiz 100%, mgs 100%, mgv 100%, mpa 100% (sab draft, live=False)
- Kul ab **246 bhasha draft 100%** hain (pichli 242 + nayi 4)
- **PASS: sab jaanch sahi**
- Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand naam barkarar, India-bandh teeno jagah (hero/legal/rules) mein "India" saaf, 4/7/15/25 ankde rules mein maujood

## Niyam barkarar
Vaada/guarantee/tip kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka (hamara nahi), withdrawal band + password/OTP kabhi nahi, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam barkarar. Ye chaaron kam-documented Tanzanian Bantu bhashayein hain — pakke native shabd jahan bharosa tha wahan, baaki Swahili loanword; jhootha native shabd nahi ghada. Koi deploy/LIVE nahi.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

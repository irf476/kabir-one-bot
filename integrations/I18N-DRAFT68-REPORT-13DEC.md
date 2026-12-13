# I18N Draft 68 Report — 13 Dec 2026

Makonde, Yao, Makhuwa aur Lomwe anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/kde.json` — Makonde (Shimakonde) draft, 118/118
- `i18n/locales/yao.json` — Yao (Chiyao) draft, 118/118
- `i18n/locales/vmw.json` — Makhuwa (Emakhuwa) draft, 118/118
- `i18n/locales/ngl.json` — Lomwe (Elomwe) draft, 118/118
- `i18n/languages.json` — kde/yao/vmw/ngl suchi mein nahi the, nayi entry jodi (kul suchi 275 → 279, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 279.

## Coverage (asal `check_i18n.py` chalaya, exit 0)
- Bhasha kul 279 (RTL 12), en strings 118
- kde 100%, yao 100%, vmw 100%, ngl 100% (sab draft, live=False)
- Kul ab **254 bhasha draft 100%** hain (pichli 250 + nayi 4)
- **PASS: sab jaanch sahi**
- Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand naam barkarar, India-bandh teeno jagah (hero/legal/rules) mein "India" saaf, 4/7/15/25 ankde rules mein maujood

## Niyam barkarar
Vaada/guarantee/tip kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka (hamara nahi), withdrawal band + password/OTP kabhi nahi, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam barkarar. Ye chaaron kam-documented Mozambique/Tanzania/Malawi Bantu bhashayein hain — pakke native shabd jahan bharosa tha wahan, baaki Swahili/Portuguese loanword, meta note mein native review ki shart saaf; jhootha native shabd nahi ghada. Koi deploy/LIVE nahi.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

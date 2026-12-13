# I18N Draft 38 Report — 13 Dec 2026

Luganda, Acholi, Luo aur Kikuyu anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/lg.json` — Luganda draft, 118/118
- `i18n/locales/ach.json` — Acholi draft, 118/118
- `i18n/locales/luo.json` — Luo (Dholuo) draft, 118/118
- `i18n/locales/ki.json` — Kikuyu (Gĩkũyũ) draft, 118/118
- `i18n/languages.json` — lg planned → draft; ach/luo/ki suchi mein nahi the, nayi entry jodi (kul suchi 156 → 159, RTL 12), sab `live_allowed: false`

## Coverage (asal check_i18n.py chalaya, exit 0)
- Bhasha kul 159 (RTL 12), en strings 118
- lg 100%, ach 100%, luo 100%, ki 100% — sab draft, live=False
- Kul ab **134 bhasha draft 100%** hain (pichli 130 + nayi 4)
- **PASS: sab jaanch sahi**
- Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar; English se identical sirf brand naam aur loanword label (Email, Password, Luo mein Objective/Risk Level)

## Niyam barkarar
Vaada/guarantee/tip kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka (hamara nahi), withdrawal band + password/OTP kabhi nahi, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

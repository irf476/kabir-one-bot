# I18N Draft 41 Report — 13 Dec 2026

Gusii, Kuria, Luhya aur Embu anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/guz.json` — Gusii (Ekegusii) draft, 118/118
- `locales/kje.json` — Kuria (Igikuria) draft, 118/118
- `locales/luy.json` — Luhya (Oluluhya) draft, 118/118
- `locales/ebu.json` — Embu (Kĩembu) draft, 118/118
- `languages.json` — guz/kje/luy/ebu suchi mein nahi the, nayi entry jodi (kul suchi 167 → 171, RTL 12), sab status draft, `live_allowed: false`

## Coverage (asal `check_i18n.py` chalaya, exit 0)
- Bhasha kul 171 (RTL 12), en strings 118
- guz 100%, kje 100%, luy 100%, ebu 100% — sab draft, live=False
- Kul ab **146 bhasha draft 100%** hain (pichli 142 + nayi 4)
- **PASS: sab jaanch sahi**
- Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar
- English se identical strings: guz/kje/luy 3-3 (brand naam + label), ebu 10 (label-roop, mer.json ki tarz)

## Niyam barkarar
Vaada/guarantee/tip kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka (hamara nahi), withdrawal band + password/OTP kabhi nahi, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Takneeki shabd (dashboard, subscription, broker, stop-loss aadi) loanword rakhe hain, sw/ki ki tarz par. Koi deploy/LIVE nahi hua.

Note: Luhya ~18 boliyon ka samooh hai; draft aam Oluluhya shabdawali mein hai — native review zaroori.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

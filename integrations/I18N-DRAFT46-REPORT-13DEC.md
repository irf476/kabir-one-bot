# I18N Draft 46 Report — 13 Dec 2026

Rendille, Borana, Gabra aur Orma anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/rel.json` — Rendille (Af Rendille) draft, 118/118
- `locales/gax.json` — Borana (Afaan Booranaa) draft, 118/118
- `locales/gab.json` — Gabra (Afaan Gabraa) draft, 118/118
- `locales/orc.json` — Orma (Afaan Ormaa) draft, 118/118
- `languages.json` — rel/gax/gab/orc suchi mein nahi the, nayi entry jodi (kul suchi 187 → 191, RTL 12), sab status draft, `live_allowed: false`

## Coverage (asal check_i18n.py chalaya, exit 0)
- Bhasha kul 191 (RTL 12), en strings 118
- rel 100%, gax 100%, gab 100%, orc 100% — sab draft, live=False
- Kul ab **166 bhasha draft 100%** hain (pichli 162 + nayi 4)
- **PASS: sab jaanch sahi**
- Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, English se identical sirf `brand.name`

## Bandishen barkarar
- Vaada/guarantee/tip kahin nahi (sirf saaf manaahi)
- Legal risk disclaimer poora
- India-bandh hero/legal/rules teeno jagah saaf (rel mein "Hindiya (India)", baaki mein "Hindii (India)")
- Broker licence broker ka (hamara nahi)
- Withdrawal band + password/OTP kabhi nahi
- Risk 4% / objective 7% / capital 15–25% ankde en.json jaise

## Note
Borana, Gabra aur Orma Oromo-parivar ki boliyan hain — draft Oromo draft se unke shabd (jaise paisa ke liye qarshii) ke saath banaya gaya hai. Rendille ke takneeki/vittiya shabd bahut seemit documented hain, isliye draft sambandhit Somali aadhar + saaf loanword par hai; har file ke `_meta.note` mein ye saaf likha hai. Koi deploy/LIVE nahi hua.

## Agla kadam
Native-speaker + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

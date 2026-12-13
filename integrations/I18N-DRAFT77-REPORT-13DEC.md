# I18N Draft 77 Report — 13 Dec 2026

Tumbuka Malawi, Ngonde, Lambya Malawi aur Sukwa anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/tum2.json` — Tumbuka (Malawi) (ChiTumbuka) draft, 118/118
- `locales/nyd.json` — Ngonde (ChiNgonde) draft, 118/118
- `locales/lai2.json` — Lambya (Malawi) (Chilambya) draft, 118/118
- `locales/suk2.json` — Sukwa (Cisukwa) draft, 118/118
- `languages.json` — chaaron nayi entry jodi (kul suchi 309 → 313, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 313

## Coverage (asal check_i18n.py chalaya, exit 0)
- Bhasha kul 313 (RTL 12), en strings 118
- tum2 100%, nyd 100%, lai2 100%, suk2 100% — sab draft, live=False
- Kul ab **289 bhasha draft 100%** hain (pichli 285 + nayi 4)
- **PASS: sab jaanch sahi**
- Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh teeno jagah (hero/legal/rules) mein "India" naam ke saath saaf

## Niyam barkarar
Vaada/guarantee/tip kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka (hamara nahi), withdrawal band + password/OTP kabhi nahi, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Tumbuka Malawi aur Lambya Malawi maujooda tum/lai base par Malawi boli/spelling ke shabd badal kar bane hain (tum2 mein 67/118, lai2 mein 31 strings mein farq). Ngonde aur Sukwa kam-documented bhashayein hain — draft kareebi Nyakyusa/Lambya/Tumbuka parivaar ke roopon par bana hai, boli ke shabd jahan maloom the wahan badle gaye, takneeki shabdon mein loanword; har file ke `_meta.note` mein native review ki shart saaf hai. Native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

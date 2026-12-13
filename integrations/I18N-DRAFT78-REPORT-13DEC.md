# I18N Draft 78 Report — 13 Dec 2026

Ndali Malawi, Nyakyusa Malawi, Wenya aur Mwamba anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/ndh2.json` — Ndali (Malawi) draft, 118/118 (ndh base se 98/118 strings alag, Malawi spelling/shabd)
- `i18n/locales/nyy2.json` — Nyakyusa (Malawi) draft, 118/118 (nyy base se 87/118 alag, Malawi boli/spelling)
- `i18n/locales/wen2.json` — Wenya draft, 118/118 (nyy se 91/118, ndh se 67/118 alag)
- `i18n/locales/mwm2.json` — Mwamba draft, 118/118 (nyy base se 54/118 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 313 → 317, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 317

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 317 (RTL 12), en strings 118 — ndh2 100%, nyy2 100%, wen2 100%, mwm2 100% (sab draft, live=False). Kul ab 293 bhasha draft 100% hain (pichli 289 + nayi 4). PASS: sab jaanch sahi. Key parity: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh teeno jagah (hero/legal/rules) mein "India" naam ke saath saaf.

## Niyam barkarar
Vaada/guarantee/tip kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka (hamara nahi), withdrawal band + password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ndali Malawi aur Nyakyusa Malawi maujooda ndh/nyy base par Malawi boli/spelling ke shabd badal kar bane hain. Wenya aur Mwamba kam-documented Nyakyusa-parivaar bhashayein hain — draft kareebi nyy/ndh parivaar ke roopon par bana hai, boli ke shabd jahan maloom the wahan badle gaye, takneeki shabdon mein loanword; har file ke `_meta.note` mein native review ki shart saaf hai. Native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

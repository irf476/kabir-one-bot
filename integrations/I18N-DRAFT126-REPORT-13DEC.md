# I18N Draft 126 Report — 13 Dec 2026

Ndau West Central, Manyika North East Central, Korekore North East Central aur Tawara North East Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/ndc23.json` — Ndau West Central draft, 118/118 (central ndc19 se 29 strings alag; west ndc6 se 32 alag; base ndc2 se 51 alag)
- `i18n/locales/mxc23.json` — Manyika North East Central draft, 118/118 (central mxc18 se 15 alag; north east mxc7 se 18 alag; base mxc se 42 alag)
- `i18n/locales/koc23.json` — Korekore North East Central draft, 118/118 (central koc18 se 32 alag; north east koc7 se 35 alag; base koc se 67 alag)
- `i18n/locales/taw23.json` — Tawara North East Central draft, 118/118 (central taw18 se 7 alag; north east taw7 se 11 alag; base taw2 se 26 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 505 → 509, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 509, duplicate code 0

## Coverage (asal `check_i18n.py` chalaya, exit 0)
Bhasha kul 509 (RTL 12), en strings 118 — ndc23 100%, mxc23 100%, koc23 100%, taw23 100%, sab draft, live=False. Kul ab **485 bhasha draft 100%** hain (pichli 481 + nayi 4). **PASS: sab jaanch sahi.**
Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki disha ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron disha-Central boli variants hain — disha ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established disha aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. Tareeka North Central / South Central / East Central / West Central jaisa: jahan disha aur Central alag the (ndc West 61, mxc North East 33, koc North East 67, taw North East 18 slots), critical slots chhod kar lagbhag aadhe slots par established disha form verbatim liya (29/15/32/7, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na disha ki copy hai, na Central ki. Critical slots par Central precedent poora rakha gaya jahan disha-Central alag the: ndc23 aur mxc23 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country; koc23 mein legal.risk_disclaimer_body, nav.home aur rules.rule_country; taw23 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country). Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

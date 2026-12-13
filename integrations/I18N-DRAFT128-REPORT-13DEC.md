# I18N Draft 128 Report — 13 Dec 2026

Ndau North East Central, Manyika North West Central, Korekore North West Central aur Tawara North West Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `i18n/locales/ndc24.json` — Ndau North East Central draft, 118/118 (central ndc19 se 24 strings alag; north east ndc8 se 29 alag; base ndc2 se 62 alag)
- `i18n/locales/mxc24.json` — Manyika North West Central draft, 118/118 (central mxc18 se 10 alag; north west mxc8 se 13 alag; base mxc se 41 alag)
- `i18n/locales/koc24.json` — Korekore North West Central draft, 118/118 (central koc18 se 35 alag; north west koc8 se 36 alag; base koc se 79 alag)
- `i18n/locales/taw24.json` — Tawara North West Central draft, 118/118 (central taw18 se 8 alag; north west taw8 se 10 alag; base taw2 se 25 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 513 → 517, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 517, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 517 (RTL 12), en strings 118 — **ndc24 100%, mxc24 100%, koc24 100%, taw24 100%**, sab draft, live=False. Kul ab **493 bhasha draft 100%** hain (pichli 489 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki disha ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron disha-Central boli variants hain — disha ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established disha aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. Tareeka North Central / South Central / East Central / West Central / North East Central jaisa: jahan disha aur Central alag the (ndc North East 53, mxc North West 23, koc North West 71, taw North West 18 slots), critical slots chhod kar lagbhag aadhe slots par established disha form verbatim liya (24/10/35/8, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na disha ki copy hai, na Central ki. Critical slots par Central precedent poora rakha gaya jahan disha-Central alag the: ndc24 mein paanchon (hero.availability_note, legal.availability_body, rules.rule_country India-bandh, legal.risk_disclaimer_body, nav.home); mxc24 mein hero.availability_note, legal.availability_body, rules.rule_country aur legal.risk_disclaimer_body; koc24 mein nav.home; taw24 mein legal.risk_disclaimer_body aur nav.home. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

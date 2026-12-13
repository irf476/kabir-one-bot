# I18N Draft 129 Report — 13 Dec 2026

Zezuru North West Central, Karanga North West Central, Kalanga North West Central aur Nambya North West Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `i18n/locales/zez24.json` — Zezuru North West Central draft, 118/118 (central zez18 se 19 strings alag; north west zez8 se 24 alag; base zez se 42 alag)
- `i18n/locales/kck46.json` — Karanga North West Central draft, 118/118 (central kck34 se 5 alag; north west kck14 se 4 alag; base kck se 11 alag)
- `i18n/locales/kck47.json` — Kalanga North West Central draft, 118/118 (central kck35 se 13 alag; north west kck15 se 16 alag; base kck2 se 29 alag)
- `i18n/locales/nmq23.json` — Nambya North West Central draft, 118/118 (central nmq17 se 12 alag; north west nmq7 se 13 alag; base nmq se 23 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 517 → 521, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 521, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 521 (RTL 12), en strings 118 — **zez24 100%, kck46 100%, kck47 100%, nmq23 100%**, sab draft, live=False. Kul ab **497 bhasha draft 100%** hain (pichli 493 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki North West ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron North-West-Central boli variants hain — North West ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established North West aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. Tareeka North Central / South Central / East Central / West Central / North East Central aur mxc24/koc24/taw24 North West Central jaisa: jahan North West aur Central alag the (zez North West 43, Karanga North West 9, Kalanga North West 29, nmq North West 25 slots), critical slots chhod kar lagbhag aadhe slots par established North West form verbatim liya (19/5/13/12, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na North West ki copy hai, na Central ki. Critical slots par Central precedent poora rakha gaya jahan North West–Central alag the: zez24 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country India-bandh); kck47 mein hero.availability_note, legal.availability_body aur nav.home; nmq23 mein legal.risk_disclaimer_body aur nav.home. kck46 mein koi critical slot North West–Central mein alag tha hi nahi, isliye India/legal/nav.home wording waise hi barkarar. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

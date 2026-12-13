# I18N Draft 127 Report — 13 Dec 2026

Zezuru North East Central, Karanga North East Central, Kalanga North East Central aur Nambya North East Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `i18n/locales/zez23.json` — Zezuru North East Central draft, 118/118 (central zez18 se 21 strings alag; north east zez7 se 25 alag; base zez se 41 alag)
- `i18n/locales/kck44.json` — Karanga North East Central draft, 118/118 (central kck34 se 4 alag; north east kck12 se 3 alag; base kck se 13 alag)
- `i18n/locales/kck45.json` — Kalanga North East Central draft, 118/118 (central kck35 se 13 alag; north east kck13 se 16 alag; base kck2 se 34 alag)
- `i18n/locales/nmq22.json` — Nambya North East Central draft, 118/118 (central nmq17 se 13 alag; north east nmq6 se 13 alag; base nmq se 21 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 509 → 513, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 513, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 513 (RTL 12), en strings 118 — **zez23 100%, kck44 100%, kck45 100%, nmq22 100%**, sab draft, live=False. Kul ab **489 bhasha draft 100%** hain (pichli 485 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki North East ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron North-East-Central boli variants hain — North East ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established North East aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. Tareeka North Central / South Central / East Central / West Central aur mxc23/koc23/taw23 North East Central jaisa: jahan North East aur Central alag the (zez North East 46, Karanga North East 7, Kalanga North East 29, nmq North East 26 slots), critical slots chhod kar lagbhag aadhe slots par established North East form verbatim liya (21/4/13/13, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na North East ki copy hai, na Central ki. Critical slots par Central precedent poora rakha gaya jahan North East–Central alag the: zez23 mein paanchon (hero.availability_note, legal.availability_body, rules.rule_country India-bandh, legal.risk_disclaimer_body, nav.home); kck45 mein hero.availability_note, legal.availability_body, nav.home aur rules.rule_country; nmq22 mein legal.risk_disclaimer_body. kck44 mein koi critical slot North East–Central mein alag tha hi nahi, isliye India/legal/nav.home wording waise hi barkarar. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

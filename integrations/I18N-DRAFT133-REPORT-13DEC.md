# I18N Draft 133 Report — 13 Dec 2026

Zezuru South West Central, Karanga South West Central, Kalanga South West Central aur Nambya South West Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `i18n/locales/zez26.json` — Zezuru South West Central draft, 118/118 (central zez18 se 18 strings alag; south west zez6 se 18 alag; base zez se 53 alag)
- `i18n/locales/kck50.json` — Karanga South West Central draft, 118/118 (central kck34 se 5 alag; south west kck10 se 4 alag; base kck se 8 alag)
- `i18n/locales/kck51.json` — Kalanga South West Central draft, 118/118 (central kck35 se 14 alag; south west composite se 17 alag; base kck2 se 27 alag)
- `i18n/locales/nmq25.json` — Nambya South West Central draft, 118/118 (central nmq17 se 11 alag; south west composite se 13 alag; base nmq se 25 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 533 → 537, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 537, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 537 (RTL 12), en strings 118 — **zez26 100%, kck50 100%, kck51 100%, nmq25 100%**, sab draft, live=False. Kul ab **513 bhasha draft 100%** hain (pichli 509 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki disha ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron South West-Central boli variants hain — South West ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established South West aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. Tareeka North Central / South Central / East Central / West Central / North East Central / North West Central / South East Central aur mxc26/koc26/taw26 South West Central jaisa: jahan South West aur Central alag the (zez South West 36, Karanga South West 9, Kalanga South West 31, nmq South West 24 slots), critical slots chhod kar lagbhag aadhe slots par established South West form verbatim liya (18/5/14/11, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na South West ki copy hai, na Central ki. Kalanga aur Nambya ki alag South West file maujood nahi thi, isliye pehle South (kck7/nmq2) aur West (kck11/nmq5) ke 33/32 alag slots ko ek-chhod-ek baant kar South West composite banaya, phir use Central (kck35/nmq17) se merge kiya; har string apni family ki South/West/Central file mein verbatim attested hai. Critical slots par Central precedent poora rakha gaya jahan South West–Central alag the: zez26 mein legal.risk_disclaimer_body; kck51 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country (India-bandh); nmq25 mein legal.risk_disclaimer_body aur nav.home. kck50 mein koi critical slot South West–Central mein alag tha hi nahi, isliye India/legal/nav.home wording waise hi barkarar. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

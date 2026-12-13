# I18N Draft 132 Report — 13 Dec 2026

Ndau South East Central, Manyika South West Central, Korekore South West Central aur Tawara South West Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `i18n/locales/ndc26.json` — Ndau South East Central draft, 118/118 (central ndc19 se 27 strings alag; south east ndc7 se 31 alag; base ndc2 se 62 alag)
- `i18n/locales/mxc26.json` — Manyika South West Central draft, 118/118 (central mxc18 se 14 alag; south west mxc6 se 16 alag; base mxc se 32 alag)
- `i18n/locales/koc26.json` — Korekore South West Central draft, 118/118 (central koc18 se 26 alag; south west koc6 se 29 alag; base koc se 80 alag)
- `i18n/locales/taw26.json` — Tawara South West Central draft, 118/118 (central taw18 se 11 alag; south west composite se 16 alag; base taw2 se 19 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 529 → 533, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 533, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 533 (RTL 12), en strings 118 — **ndc26 100%, mxc26 100%, koc26 100%, taw26 100%**, sab draft, live=False. Kul ab **509 bhasha draft 100%** hain (pichli 505 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki disha ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron disha-Central boli variants hain — disha ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established disha aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. Tareeka North Central / South Central / East Central / West Central / North East Central / North West Central / South East Central jaisa: jahan disha aur Central alag the (ndc South East 58, mxc South West 30, koc South West 55, taw South West 27 slots), critical slots chhod kar lagbhag aadhe slots par established disha form verbatim liya (27/14/26/11, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na disha ki copy hai, na Central ki. Tawara ki alag South West file maujood nahi thi, isliye pehle South (taw4) aur West (taw6) ke 23 alag slots ko ek-chhod-ek baant kar South West composite banaya, phir use Central (taw18) se merge kiya; har string taw4/taw6/taw18 mein verbatim attested hai. Critical slots par Central precedent poora rakha gaya jahan disha-Central alag the: ndc26 aur taw26 mein paanchon (hero.availability_note, legal.availability_body, rules.rule_country India-bandh, legal.risk_disclaimer_body, nav.home); mxc26 mein hero.availability_note, legal.availability_body aur rules.rule_country; koc26 mein hero.availability_note, legal.availability_body, rules.rule_country aur legal.risk_disclaimer_body. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

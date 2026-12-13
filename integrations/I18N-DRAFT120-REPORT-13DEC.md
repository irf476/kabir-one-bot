# I18N Draft 120 Report — 13 Dec 2026

Ndau North Central, Manyika South Central, Korekore South Central aur Tawara South Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/ndc20.json` — Ndau North Central draft, 118/118 (central ndc19 se 27 strings alag; north ndc4 se 32 alag; base ndc2 se 46 alag)
- `i18n/locales/mxc20.json` — Manyika South Central draft, 118/118 (central mxc18 se 15 alag; south mxc2 se 18 alag; base mxc se 26 alag)
- `i18n/locales/koc20.json` — Korekore South Central draft, 118/118 (central koc18 se 32 alag; south koc2 se 35 alag; base koc se 72 alag)
- `i18n/locales/taw20.json` — Tawara South Central draft, 118/118 (central taw18 se 10 alag; south taw4 se 12 alag; base taw2 se 18 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 481 → 485, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 485, duplicate code 0

## Coverage (asal `check_i18n.py` chalaya, exit 0)
Bhasha kul 485 (RTL 12), en strings 118 — ndc20 100%, mxc20 100%, koc20 100%, taw20 100%, sab draft, live=False. Kul ab **461 bhasha draft 100%** hain (pichli 457 + nayi 4). **PASS: sab jaanch sahi.**
Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki kisi purani file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron disha-Central boli variants hain — disha ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established disha aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. Tareeka mxc19/koc19/taw19/zez19 North Central jaisa: jahan disha aur Central alag the (ndc North 59, mxc South 33, koc South 67, taw South 22 slots), critical slots chhod kar lagbhag aadhe slots par established disha form verbatim liya (27/15/32/10, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na disha ki copy hai, na Central ki. Critical slots par Central precedent poora rakha gaya jahan disha-Central alag the: ndc20 mein paanchon (hero.availability_note, legal.availability_body, rules.rule_country India-bandh, legal.risk_disclaimer_body, nav.home Kumba — North Kumuzi nahi); mxc20/taw20 mein teeno India slots (mxc20 mein South nyamusi wala Central roop barkarar, taw20 mein West ikozvino wala Central roop barkarar); koc20 mein teeno India slots aur legal.risk_disclaimer_body. mxc20/koc20/taw20 mein nav.home aur (mxc20/taw20 mein) legal.risk_disclaimer_body disha-Central mein alag the hi nahi, isliye wording waise hi barkarar. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

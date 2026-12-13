# I18N Draft 134 Report — 13 Dec 2026

Ndau South West Central, Manyika North South Central, Korekore North South Central aur Tawara North South Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `i18n/locales/ndc27.json` — Ndau South West Central draft, 118/118 (central ndc19 se 29 strings alag; south west ndc10 se 32 alag; base ndc2 se 57 alag)
- `i18n/locales/mxc27.json` — Manyika North South Central draft, 118/118 (central mxc18 se 12 alag; north south mxc11 se 13 alag; base mxc se 41 alag)
- `i18n/locales/koc27.json` — Korekore North South Central draft, 118/118 (central koc18 se 30 alag; north south koc11 se 33 alag; base koc se 81 alag)
- `i18n/locales/taw27.json` — Tawara North South Central draft, 118/118 (central taw18 se 8 alag; north south taw11 se 10 alag; base taw2 se 25 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 537 → 541, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 541, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 541 (RTL 12), en strings 118 — **ndc27 100%, mxc27 100%, koc27 100%, taw27 100%**, sab draft, live=False. Kul ab **517 bhasha draft 100%** hain (pichli 513 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki disha ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron disha-Central boli variants hain — disha ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established disha aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. Tareeka North Central / South Central / East Central / West Central / North East Central / North West Central / South East Central / South West Central jaisa: jahan disha aur Central alag the (ndc South West 61, mxc North South 25, koc North South 63, taw North South 18 slots), critical slots chhod kar lagbhag aadhe slots par established disha form verbatim liya (29/12/30/8, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na disha ki copy hai, na Central ki. Critical slots par Central precedent poora rakha gaya jahan disha-Central alag the: ndc27 mein hero.availability_note, legal.availability_body, rules.rule_country (India-bandh) aur legal.risk_disclaimer_body; mxc27 mein legal.risk_disclaimer_body; koc27 mein rules.rule_country, legal.risk_disclaimer_body aur nav.home; taw27 mein hero.availability_note, legal.availability_body aur rules.rule_country. Baaki critical slots disha-Central mein alag the hi nahi, isliye wording waise hi barkarar. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

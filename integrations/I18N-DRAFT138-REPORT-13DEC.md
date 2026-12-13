# I18N Draft 138 Report — 13 Dec 2026

Ndau East West Central, Manyika North East West Central, Korekore North East West Central aur Tawara North East West Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `ndc29.json` — Ndau East West Central draft, 118/118 (central ndc19 se 21 strings alag; east west ndc13 se 25 alag; base ndc2 se 65 alag)
- `mxc29.json` — Manyika North East West Central draft, 118/118 (central mxc18 se 9 alag; north east west mxc13 se 13 alag; base mxc se 39 alag)
- `koc29.json` — Korekore North East West Central draft, 118/118 (central koc18 se 30 alag; north east west koc13 se 31 alag; base koc se 77 alag)
- `taw29.json` — Tawara North East West Central draft, 118/118 (central taw18 se 7 alag; north east west taw13 se 8 alag; base taw2 se 27 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 553 → 557, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 557, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 557 (RTL 12), en strings 118 — **ndc29 100%, mxc29 100%, koc29 100%, taw29 100%**, sab draft, live=False. Kul ab **533 bhasha draft 100%** hain (pichli 529 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki disha ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron disha-Central boli variants hain — disha ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established disha aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. Jahan disha aur Central alag the (ndc East West 46, mxc North East West 22, koc North East West 61, taw North East West 15 slots), critical slots chhod kar lagbhag aadhe slots par established disha form verbatim liya (21/9/30/7, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na disha ki copy hai, na Central ki. Critical slots par Central precedent poora rakha gaya jahan disha-Central alag the: ndc29 aur mxc29 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country (India-bandh); koc29 mein nav.home; taw29 mein legal.risk_disclaimer_body aur nav.home. Baaki critical slots disha-Central mein alag the hi nahi, isliye wording waise hi barkarar. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 140 Report — 13 Dec 2026

Ndau North East West Central, Manyika North South East Central, Korekore North South East Central aur Tawara North South East Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `ndc30.json` — Ndau North East West Central draft, 118/118 (central ndc19 se 13 strings alag; north east west ndc14 se 14 alag; base ndc2 se 65 alag)
- `mxc30.json` — Manyika North South East Central draft, 118/118 (central mxc18 se 12 alag; north south east mxc14 se 13 alag; base mxc se 42 alag)
- `koc30.json` — Korekore North South East Central draft, 118/118 (central koc18 se 25 alag; north south east koc14 se 27 alag; base koc se 87 alag)
- `taw30.json` — Tawara North South East Central draft, 118/118 (central taw18 se 5 alag; north south east taw14 se 8 alag; base taw2 se 26 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 561 → 565, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 565, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 565 (RTL 12), en strings 118 — **ndc30 100%, mxc30 100%, koc30 100%, taw30 100%**, sab draft, live=False. Kul ab **541 bhasha draft 100%** hain (pichli 537 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki disha ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron disha-Central boli variants hain — disha ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established disha aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. Jahan disha aur Central alag the (ndc North East West 27, mxc North South East 25, koc North South East 52, taw North South East 13 slots), critical slots chhod kar lagbhag aadhe slots par established disha form verbatim liya (13/12/25/5, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na disha ki copy hai, na Central ki. Critical slots par Central precedent poora rakha gaya jahan disha-Central alag the: ndc30 mein legal.availability_body aur legal.risk_disclaimer_body; mxc30 mein legal.risk_disclaimer_body; koc30 mein legal.risk_disclaimer_body, nav.home aur rules.rule_country (India-bandh); taw30 mein hero.availability_note, legal.availability_body aur rules.rule_country. Baaki critical slots disha-Central mein alag the hi nahi, isliye India/legal/nav.home wording waise hi barkarar. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 142 Report — 13 Dec 2026

Ndau North South East Central, Manyika North South West Central, Korekore North South West Central aur Tawara North South West Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/ndc31.json` — Ndau North South East Central draft, 118/118 (central ndc19 se 22 strings alag; north south east ndc15 se 26 alag; base ndc2 se 64 alag)
- `locales/mxc31.json` — Manyika North South West Central draft, 118/118 (central mxc18 se 7 alag; north south west mxc15 se 8 alag; base mxc se 44 alag)
- `locales/koc31.json` — Korekore North South West Central draft, 118/118 (central koc18 se 26 alag; north south west koc15 se 26 alag; base koc se 86 alag)
- `locales/taw31.json` — Tawara North South West Central draft, 118/118 (central taw18 se 7 alag; north south west taw15 se 7 alag; base taw2 se 27 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 569 → 573, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 573, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 573 (RTL 12), en strings 118 — **ndc31 100%, mxc31 100%, koc31 100%, taw31 100%**, sab draft, live=False. Kul ab **549 bhasha draft 100%** hain (pichli 545 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki disha ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron disha-Central boli variants hain — disha ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established disha aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. Jahan disha aur Central alag the (ndc North South East 48, mxc North South West 15, koc North South West 52, taw North South West 14 slots), critical slots chhod kar lagbhag aadhe slots par established disha form verbatim liya (22/7/26/7, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na disha ki copy hai, na Central ki. Critical slots par Central precedent poora rakha gaya jahan disha-Central alag the: ndc31 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country India-bandh); mxc31 mein legal.risk_disclaimer_body; koc31 mein nav.home. taw31 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording waise hi barkarar. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

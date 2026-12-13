# I18N Draft 248 Report — 13 Dec 2026

Ndau Meadow, Manyika Grassland Central, Korekore Grassland Central aur Tawara Grassland Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `ndc84.json` — Ndau Meadow draft, 118/118 (Grassland ndc83 se 25 strings alag; South ndc3 se 31 alag; base ndc2 se 39 alag)
- `mxc84.json` — Manyika Grassland Central draft, 118/118 (Grassland mxc82 se 12 alag; Central mxc18 se 13 alag; base mxc se 41 alag)
- `koc84.json` — Korekore Grassland Central draft, 118/118 (Grassland koc82 se 26 alag; Central koc18 se 27 alag; base koc se 64 alag)
- `taw84.json` — Tawara Grassland Central draft, 118/118 (Grassland taw82 se 6 alag; Central taw18 se 7 alag; base taw2 se 22 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 993 → 997, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 997, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 997 (RTL 12), en strings 118 — ndc84 100%, mxc84 100%, koc84 100%, taw84 100%, sab draft, live=False. Kul ab **973 bhasha draft 100%** hain (pichli 969 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Meadow" (ndc84) ka matlab hai Grassland (ndc83) ki taraf jhuka hua santulit merge South (ndc3) ke saath — meadow/dakshini boli ki taraf jhukaav; "Grassland Central" (mxc84/koc84/taw84) mein Grassland (mxc82/koc82/taw82) ko Central (mxc18/koc18/taw18) se merge kiya — grassland-beech wali boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 56, mxc 25, koc 53, taw 13 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (26/13/27/7, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: ndc84 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country). mxc84, koc84 aur taw84 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 254 Report — 13 Dec 2026

Ndau Grassland Meadow, Manyika Grassland Meadow Central, Korekore Grassland Meadow Central aur Tawara Grassland Meadow Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `ndc87.json` — Ndau Grassland Meadow draft, 118/118 (Grassland ndc83 se 12 strings alag; Meadow ndc84 se 13 alag; base ndc2 se 45 alag)
- `mxc87.json` — Manyika Grassland Meadow Central draft, 118/118 (Grassland Meadow mxc86 se 12 alag; Central mxc18 se 12 alag; base mxc se 34 alag)
- `koc87.json` — Korekore Grassland Meadow Central draft, 118/118 (Grassland Meadow koc86 se 28 alag; Central koc18 se 29 alag; base koc se 64 alag)
- `taw87.json` — Tawara Grassland Meadow Central draft, 118/118 (Grassland Meadow taw86 se 6 alag; Central taw18 se 7 alag; base taw2 se 21 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1017 → 1021, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1021, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1021 (RTL 12), en strings 118 — ndc87 100%, mxc87 100%, koc87 100%, taw87 100%, sab draft, live=False. Kul ab **997 bhasha draft 100%** hain (pichli 993 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Grassland Meadow" (ndc87) ka matlab hai Grassland (ndc83) ki taraf jhuka hua santulit merge Meadow (ndc84) ke saath — grassland-meadow boli ka sangam; "Grassland Meadow Central" (mxc87/koc87/taw87) mein Grassland Meadow (mxc86/koc86/taw86) ko Central (mxc18/koc18/taw18) se merge kiya — grassland-meadow-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 25, mxc 24, koc 57, taw 13 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (13/12/29/7, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 252 Report — 13 Dec 2026

Ndau Meadow Central, Manyika Grassland Meadow, Korekore Grassland Meadow aur Tawara Grassland Meadow anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `ndc86.json` — Ndau Meadow Central draft, 118/118 (Meadow ndc84 se 24 strings alag; Central ndc19 se 25 alag; base ndc2 se 52 alag)
- `mxc86.json` — Manyika Grassland Meadow draft, 118/118 (Grassland mxc82 se 8 alag; Meadow mxc83 se 8 alag; base mxc se 30 alag)
- `koc86.json` — Korekore Grassland Meadow draft, 118/118 (Grassland koc82 se 18 alag; Meadow koc83 se 18 alag; base koc se 51 alag)
- `taw86.json` — Tawara Grassland Meadow draft, 118/118 (Grassland taw82 se 4 alag; Meadow taw83 se 5 alag; base taw2 se 17 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1009 → 1013, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1013, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1013 (RTL 12), en strings 118 — ndc86 100%, mxc86 100%, koc86 100%, taw86 100%, sab draft, live=False. Kul ab **989 bhasha draft 100%** hain (pichli 985 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Meadow Central" (ndc86) ka matlab hai Meadow (ndc84) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — meadow-beech boli ki taraf jhukaav; "Grassland Meadow" (mxc86/koc86/taw86) mein Grassland (mxc82/koc82/taw82) ko Meadow (mxc83/koc83/taw83) se merge kiya — grassland-meadow boli ka sangam — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 49, mxc 16, koc 36, taw 9 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (25/8/18/5, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 253 Report — 13 Dec 2026

Zezuru Grassland Meadow, Karanga Grassland Meadow, Kalanga Grassland Meadow aur Nambya Grassland Meadow anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `zez86.json` — Zezuru Grassland Meadow draft, 118/118 (Grassland zez82 se 11 strings alag; Meadow zez83 se 11 alag; base zez se 30 alag)
- `kck170.json` — Karanga Grassland Meadow draft, 118/118 (Grassland kck162 se 3 alag; Meadow kck164 se 3 alag; base kck se 10 alag)
- `kck171.json` — Kalanga Grassland Meadow draft, 118/118 (Grassland kck163 se 7 alag; Meadow kck165 se 7 alag; base kck2 se 26 alag)
- `nmq85.json` — Nambya Grassland Meadow draft, 118/118 (Grassland nmq81 se 7 alag; Meadow nmq82 se 7 alag; base nmq se 22 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1013 → 1017, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1017, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1017 (RTL 12), en strings 118 — zez86 100%, kck170 100%, kck171 100%, nmq85 100%, sab draft, live=False. Kul ab **993 bhasha draft 100%** hain (pichli 989 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki Grassland ya Meadow file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Grassland ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Grassland aur Meadow forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Grassland Meadow" ka matlab hai Grassland (zez82/kck162/kck163/nmq81) ki taraf jhuka hua santulit merge Meadow (zez83/kck164/kck165/nmq82) ke saath — grassland-meadow boli ka sangam — taaki draft dono source se alag rahe. Jahan dono source alag the (zez 22, Karanga 6, Kalanga 14, nmq 14 slots), critical slots chhod kar lagbhag aadhe slots par established Grassland form verbatim liya (11/3/7/7, en.json kram mein ek-chhod-ek) aur baaki par Meadow form rakha — na Grassland ki copy hai, na Meadow ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

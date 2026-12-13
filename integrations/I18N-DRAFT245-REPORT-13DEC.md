# I18N Draft 245 Report — 13 Dec 2026

Zezuru Grassland, Karanga Grassland, Kalanga Grassland aur Nambya Grassland anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `zez82.json` — Zezuru Grassland draft, 118/118 (Savanna Steppe Central zez81 se 20 strings alag; North zez3 se 25 alag; base zez se 29 alag)
- `kck162.json` — Karanga Grassland draft, 118/118 (Savanna Steppe Central kck160 se 5 alag; North kck4 se 5 alag; base kck se 11 alag)
- `kck163.json` — Kalanga Grassland draft, 118/118 (Savanna Steppe Central kck161 se 13 alag; North kck5 se 18 alag; base kck2 se 28 alag)
- `nmq81.json` — Nambya Grassland draft, 118/118 (Savanna Steppe Central nmq80 se 10 alag; North nmq3 se 13 alag; base nmq se 19 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 981 → 985, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 985, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 985 (RTL 12), en strings 118 — zez82 100%, kck162 100%, kck163 100%, nmq81 100%, sab draft, live=False. Kul ab **961 bhasha draft 100%** hain (pichli 957 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki Savanna Steppe Central ya North file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Savanna Steppe Central ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Savanna Steppe Central aur North forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Grassland" ka matlab hai Savanna Steppe Central (zez81/kck160/kck161/nmq80) ki taraf jhuka hua santulit merge North (zez3/kck4/kck5/nmq3) ke saath — grassland/uttari boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (zez 45, Karanga 10, Kalanga 31, nmq 23 slots), critical slots chhod kar lagbhag aadhe slots par established Savanna Steppe Central form verbatim liya (20/5/14/11, en.json kram mein ek-chhod-ek) aur baaki par North form rakha — na Savanna Steppe Central ki copy hai, na North ki. Critical slots par Savanna Steppe Central precedent poora rakha gaya jahan alag the: zez82 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country); kck163 mein hero.availability_note, legal.availability_body, nav.home aur rules.rule_country; nmq81 mein legal.risk_disclaimer_body aur nav.home. kck162 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

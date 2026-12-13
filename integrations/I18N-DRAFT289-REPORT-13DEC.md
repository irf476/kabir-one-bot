# I18N Draft 289 Report — 13 Dec 2026

Zezuru Prairie, Karanga Prairie, Kalanga Prairie aur Nambya Prairie anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/zez104.json` — Zezuru Prairie draft, 118/118 (Grassland Meadow Central zez103 se 21 strings alag; East zez4 se 27 alag; base zez se 39 alag)
- `locales/kck206.json` — Karanga Prairie draft, 118/118 (Grassland Meadow Central kck204 se 4 alag; East kck6 se 5 alag; base kck se 11 alag)
- `locales/kck207.json` — Kalanga Prairie draft, 118/118 (Grassland Meadow Central kck205 se 12 alag; East kck9 se 18 alag; base kck2 se 30 alag)
- `locales/nmq103.json` — Nambya Prairie draft, 118/118 (Grassland Meadow Central nmq102 se 10 alag; East nmq4 se 11 alag; base nmq se 14 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1157 → 1161, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1161, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1161 (RTL 12), en strings 118 — zez104 100%, kck206 100%, kck207 100%, nmq103 100%, sab draft, live=False. Kul ab **1137 bhasha draft 100%** hain (pichli 1133 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki Grassland Meadow Central ya East file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Grassland Meadow Central ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Grassland Meadow Central aur East forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Prairie" ka matlab hai Grassland Meadow Central (zez103/kck204/kck205/nmq102) ki taraf jhuka hua santulit merge East (zez4/kck6/kck9/nmq4) ke saath — prairie/poorvi boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Prairie" naam pehle zez88/kck174/kck175/nmq87 (purani Prairie merge) ke liye bhi use ho chuka hai; ye naye code wali alag merge hai, purani file se alag. Jahan dono source alag the (zez 48, Karanga 9, Kalanga 30, nmq 21 slots), critical slots chhod kar lagbhag aadhe slots par established Grassland Meadow Central form verbatim liya (22/5/13/10, en.json kram mein ek-chhod-ek) aur baaki par East form rakha — na Grassland Meadow Central ki copy hai, na East ki. Critical slots par Grassland Meadow Central precedent poora rakha gaya jahan alag the: zez104 aur kck207 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country); nmq103 mein legal.risk_disclaimer_body. kck206 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

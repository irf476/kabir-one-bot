# I18N Draft 277 — 13 Dec 2026

Zezuru Grassland, Karanga Grassland, Kalanga Grassland aur Nambya Grassland anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez98.json` — Zezuru Grassland draft, 118/118 (Savanna Central zez97 se 17 strings alag; North zez3 se 22 alag; base zez se 30 alag)
- `locales/kck194.json` — Karanga Grassland draft, 118/118 (Savanna Central kck192 se 5 alag; North kck4 se 4 alag; base kck se 11 alag)
- `locales/kck195.json` — Kalanga Grassland draft, 118/118 (Savanna Central kck193 se 13 alag; North kck5 se 16 alag; base kck2 se 26 alag)
- `locales/nmq97.json` — Nambya Grassland draft, 118/118 (Savanna Central nmq96 se 13 alag; North nmq3 se 15 alag; base nmq se 17 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1109 → 1113, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1113, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1113 (RTL 12), en strings 118 — zez98 100%, kck194 100%, kck195 100%, nmq97 100%, sab draft, live=False. Kul ab **1089 bhasha draft 100%** hain (pichli 1085 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki Savanna Central ya North file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Savanna Central ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Savanna Central aur North forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Grassland" ka matlab hai Savanna Central (zez97/kck192/kck193/nmq96) ki taraf jhuka hua santulit merge North (zez3/kck4/kck5/nmq3) ke saath — grassland/uttari boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Grassland" naam pehle zez82/kck162/kck163/nmq81 (purani Grassland merge) ke liye bhi use ho chuka hai; ye naye code wali alag merge hai, purani file se alag. Jahan dono source alag the (zez 39, Karanga 9, Kalanga 29, nmq 28 slots), critical slots chhod kar lagbhag aadhe slots par established Savanna Central form verbatim liya (17/4/12/13, en.json kram mein ek-chhod-ek) aur baaki par North form rakha — na Savanna Central ki copy hai, na North ki. Critical slots par Savanna Central precedent poora rakha gaya jahan alag the: zez98 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country); kck195 mein hero.availability_note, legal.availability_body, nav.home aur rules.rule_country; nmq97 mein legal.risk_disclaimer_body aur nav.home. kck194 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

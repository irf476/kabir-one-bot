# I18N Draft 329 Report — 13 Dec 2026

Zezuru Grassland, Karanga Grassland, Kalanga Grassland aur Nambya Grassland anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `i18n/locales/zez124.json` — Zezuru Grassland draft, 118/118 (Steppe Central zez123 se 17 strings alag; North zez3 se 22 alag; base zez se 28 alag)
- `i18n/locales/kck246.json` — Karanga Grassland draft, 118/118 (Steppe Central kck244 se 3 alag; North kck4 se 3 alag; base kck se 12 alag)
- `i18n/locales/kck247.json` — Kalanga Grassland draft, 118/118 (Steppe Central kck245 se 9 alag; North kck5 se 14 alag; base kck2 se 21 alag)
- `i18n/locales/nmq123.json` — Nambya Grassland draft, 118/118 (Steppe Central nmq122 se 11 alag; North nmq3 se 13 alag; base nmq se 17 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 1317 → 1321, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1321, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1321 (RTL 12), en strings 118 — **zez124 100%, kck246 100%, kck247 100%, nmq123 100%**, sab draft, live=False. Kul ab **1297 bhasha draft 100%** hain (pichli 1293 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki Steppe Central ya North file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Steppe Central ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Steppe Central aur North forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Grassland" ka matlab hai Steppe Central (zez123/kck244/kck245/nmq122) ki taraf jhuka hua santulit merge North (zez3/kck4/kck5/nmq3) ke saath — grassland/uttari boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Grassland" naam pehle zez112/kck222/kck223/nmq111 (aur us se pehle zez98/kck194/kck195/nmq97 aur zez82/kck162/kck163/nmq81) ke liye bhi use ho chuka hai; ye naye code wali alag merge hai, purani files se alag. Jahan dono source alag the (zez 39, Karanga 6, Kalanga 23, nmq 24 slots), critical slots chhod kar lagbhag aadhe slots par established Steppe Central form verbatim liya (17/3/10/11, en.json kram mein ek-chhod-ek) aur baaki par North form rakha — na Steppe Central ki copy hai, na North ki. Critical slots par Steppe Central precedent poora rakha gaya jahan alag the: zez124 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country); kck247 mein hero.availability_note, legal.availability_body, nav.home aur rules.rule_country; nmq123 mein legal.risk_disclaimer_body aur nav.home. kck246 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

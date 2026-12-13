# I18N Draft 333 Report — 13 Dec 2026

Zezuru Meadow, Karanga Meadow, Kalanga Meadow aur Nambya Meadow anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/zez126.json` — Zezuru Meadow draft, 118/118 (Grassland Central zez125 se 19 strings alag; South zez2 se 20 alag; base zez se 37 alag)
- `locales/kck250.json` — Karanga Meadow draft, 118/118 (Grassland Central kck248 se 6 alag; South kck3 se 6 alag; base kck se 6 alag)
- `locales/kck251.json` — Kalanga Meadow draft, 118/118 (Grassland Central kck249 se 13 alag; South kck7 se 17 alag; base kck2 se 23 alag)
- `locales/nmq125.json` — Nambya Meadow draft, 118/118 (Grassland Central nmq124 se 13 alag; South nmq2 se 15 alag; base nmq se 23 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1333 → 1337, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1337, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1337 (RTL 12), en strings 118 — zez126 100%, kck250 100%, kck251 100%, nmq125 100%, sab draft, live=False. Kul ab **1313 bhasha draft 100%** hain (pichli 1309 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki Grassland Central ya South file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Grassland Central ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Grassland Central aur South forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Meadow" ka matlab hai Grassland Central (zez125/kck248/kck249/nmq124) ki taraf jhuka hua santulit merge South (zez2/kck3/kck7/nmq2) ke saath — meadow/dakshini boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Meadow" naam pehle zez114/kck226/kck227/nmq113 (aur us se pehle zez100/kck198/kck199/nmq99 aur zez83/kck164/kck165/nmq82) ke liye bhi use ho chuka hai; ye naye code wali alag merge hai, purani files se alag. Jahan dono source alag the (zez 39, Karanga 12, Kalanga 30, nmq 28 slots), critical slots chhod kar lagbhag aadhe slots par established Grassland Central form verbatim liya (20/6/17/15, en.json kram mein ek-chhod-ek) aur baaki par South form rakha — na Grassland Central ki copy hai, na South ki. Critical slots par Grassland Central precedent poora rakha gaya jahan alag the: zez126 mein legal.risk_disclaimer_body; kck251 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country; nmq125 mein legal.risk_disclaimer_body aur nav.home. kck250 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

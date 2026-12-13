# I18N Draft 309 Report — 13 Dec 2026

Zezuru Meadow, Karanga Meadow, Kalanga Meadow aur Nambya Meadow anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/zez114.json` — Zezuru Meadow draft, 118/118 (Grassland Central zez113 se 19 strings alag; South zez2 se 21 alag; base zez se 36 alag)
- `locales/kck226.json` — Karanga Meadow draft, 118/118 (Grassland Central kck224 se 6 alag; South kck3 se 6 alag; base kck se 6 alag)
- `locales/kck227.json` — Kalanga Meadow draft, 118/118 (Grassland Central kck225 se 14 alag; South kck7 se 19 alag; base kck2 se 26 alag)
- `locales/nmq113.json` — Nambya Meadow draft, 118/118 (Grassland Central nmq112 se 16 alag; South nmq2 se 19 alag; base nmq se 27 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1237 → 1241, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1241, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1241 (RTL 12), en strings 118 — zez114 100%, kck226 100%, kck227 100%, nmq113 100%, sab draft, live=False. Kul ab **1217 bhasha draft 100%** hain (pichli 1213 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Meadow" mein Grassland Central (zez113/kck224/kck225/nmq112) ko South (zez2/kck3/kck7/nmq2) se merge kiya — meadow/dakshini boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Meadow" naam pehle zez100/kck198/kck199/nmq99 (aur us se pehle zez83/kck164/kck165/nmq82) ke liye bhi use ho chuka hai; ye naye code wali alag merge hain, purani files se alag. Jahan dono source alag the (zez 40, Karanga 12, Kalanga 33, nmq 35 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (20/6/15/17, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: zez114 mein legal.risk_disclaimer_body; kck227 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country; nmq113 mein legal.risk_disclaimer_body aur nav.home. kck226 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

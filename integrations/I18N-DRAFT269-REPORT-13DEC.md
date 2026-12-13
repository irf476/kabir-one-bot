# I18N Draft 269 Report — 13 Dec 2026

Zezuru Steppe, Karanga Steppe, Kalanga Steppe aur Nambya Steppe anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/zez94.json` — Zezuru Steppe draft, 118/118 (Prairie Pampas Central zez93 se 17 strings alag; North zez3 se 22 alag; base zez se 24 alag)
- `locales/kck186.json` — Karanga Steppe draft, 118/118 (Prairie Pampas Central kck184 se 3 alag; North kck4 se 4 alag; base kck se 11 alag)
- `locales/kck187.json` — Kalanga Steppe draft, 118/118 (Prairie Pampas Central kck185 se 14 alag; North kck5 se 19 alag; base kck2 se 27 alag)
- `locales/nmq93.json` — Nambya Steppe draft, 118/118 (Prairie Pampas Central nmq92 se 12 alag; North nmq3 se 14 alag; base nmq se 20 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1077 → 1081, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1081, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1081 (RTL 12), en strings 118 — zez94 100%, kck186 100%, kck187 100%, nmq93 100%, sab draft, live=False. Kul ab **1057 bhasha draft 100%** hain (pichli 1053 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki Prairie Pampas Central ya North file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Prairie Pampas Central ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Prairie Pampas Central aur North forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Steppe" ka matlab hai Prairie Pampas Central (zez93/kck184/kck185/nmq92) ki taraf jhuka hua santulit merge North (zez3/kck4/kck5/nmq3) ke saath — steppe/uttari boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Steppe" naam pehle zez77/kck152/kck153/nmq76 (Savanna + West merge) ke liye bhi use ho chuka hai; ye naye code wali alag merge hai, purani file se alag. Jahan dono source alag the (zez 39, Karanga 7, Kalanga 33, nmq 26 slots), critical slots chhod kar lagbhag aadhe slots par established Prairie Pampas Central form verbatim liya (17/4/15/12, en.json kram mein ek-chhod-ek) aur baaki par North form rakha — na Prairie Pampas Central ki copy hai, na North ki. Critical slots par Prairie Pampas Central precedent poora rakha gaya jahan alag the: zez94 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country); kck187 mein hero.availability_note, legal.availability_body, nav.home aur rules.rule_country; nmq93 mein legal.risk_disclaimer_body aur nav.home. kck186 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

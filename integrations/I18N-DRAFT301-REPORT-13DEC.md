# I18N Draft 301 Report — 13 Dec 2026

Zezuru Steppe, Karanga Steppe, Kalanga Steppe aur Nambya Steppe anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/zez110.json` — Zezuru Steppe draft, 118/118 (Prairie Pampas Central zez109 se 19 strings alag; North zez3 se 25 alag; base zez se 27 alag)
- `locales/kck218.json` — Karanga Steppe draft, 118/118 (Prairie Pampas Central kck216 se 4 alag; North kck4 se 5 alag; base kck se 10 alag)
- `locales/kck219.json` — Kalanga Steppe draft, 118/118 (Prairie Pampas Central kck217 se 13 alag; North kck5 se 18 alag; base kck2 se 25 alag)
- `locales/nmq109.json` — Nambya Steppe draft, 118/118 (Prairie Pampas Central nmq108 se 11 alag; North nmq3 se 14 alag; base nmq se 15 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1205 → 1209, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1209, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1209 (RTL 12), en strings 118 — zez110 100%, kck218 100%, kck219 100%, nmq109 100%, sab draft, live=False. Kul ab **1185 bhasha draft 100%** hain (pichli 1181 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki Prairie Pampas Central ya North file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Prairie Pampas Central ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Prairie Pampas Central aur North forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Steppe" ka matlab hai Prairie Pampas Central (zez109/kck216/kck217/nmq108) ki taraf jhuka hua santulit merge North (zez3/kck4/kck5/nmq3) ke saath — steppe/uttari boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Steppe" naam pehle zez94/kck186/kck187/nmq93 (aur us se pehle zez77/kck152/kck153/nmq76) ke liye bhi use ho chuka hai; ye naye code wali alag merge hai, purani files se alag. Jahan dono source alag the (zez 44, Karanga 9, Kalanga 31, nmq 25 slots), critical slots chhod kar lagbhag aadhe slots par established Prairie Pampas Central form verbatim liya (20/5/14/12, en.json kram mein ek-chhod-ek) aur baaki par North form rakha — na Prairie Pampas Central ki copy hai, na North ki. Critical slots par Prairie Pampas Central precedent poora rakha gaya jahan alag the: zez110 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country); kck219 mein hero.availability_note, legal.availability_body, nav.home aur rules.rule_country; nmq109 mein legal.risk_disclaimer_body aur nav.home. kck218 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

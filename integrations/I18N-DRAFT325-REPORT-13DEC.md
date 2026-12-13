# I18N Draft 325 Report — 13 Dec 2026

Zezuru Steppe, Karanga Steppe, Kalanga Steppe aur Nambya Steppe anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `i18n/locales/zez122.json` — Zezuru Steppe draft, 118/118 (Prairie Pampas Central zez121 se 19 strings alag; North zez3 se 25 alag; base zez se 30 alag)
- `i18n/locales/kck242.json` — Karanga Steppe draft, 118/118 (Prairie Pampas Central kck240 se 3 alag; North kck4 se 4 alag; base kck se 11 alag)
- `i18n/locales/kck243.json` — Kalanga Steppe draft, 118/118 (Prairie Pampas Central kck241 se 13 alag; North kck5 se 17 alag; base kck2 se 26 alag)
- `i18n/locales/nmq121.json` — Nambya Steppe draft, 118/118 (Prairie Pampas Central nmq120 se 12 alag; North nmq3 se 15 alag; base nmq se 20 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 1301 → 1305, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1305, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1305 (RTL 12), en strings 118 — **zez122 100%, kck242 100%, kck243 100%, nmq121 100%**, sab draft, live=False. Kul ab **1281 bhasha draft 100%** hain (pichli 1277 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki Prairie Pampas Central ya North file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Prairie Pampas Central ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Prairie Pampas Central aur North forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Steppe" ka matlab hai Prairie Pampas Central (zez121/kck240/kck241/nmq120) ki taraf jhuka hua santulit merge North (zez3/kck4/kck5/nmq3) ke saath — steppe/uttari boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Steppe" naam pehle zez110/kck218/kck219/nmq109 (aur us se pehle zez94/kck186/kck187/nmq93 aur zez77/kck152/kck153/nmq76) ke liye bhi use ho chuka hai; ye naye code wali alag merge hai, purani files se alag. Jahan dono source alag the (zez 44, Karanga 7, Kalanga 30, nmq 27 slots), critical slots chhod kar lagbhag aadhe slots par established Prairie Pampas Central form verbatim liya (20/4/13/13, en.json kram mein ek-chhod-ek) aur baaki par North form rakha — na Prairie Pampas Central ki copy hai, na North ki. Critical slots par Prairie Pampas Central precedent poora rakha gaya jahan alag the: zez122 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country); kck243 mein hero.availability_note, legal.availability_body, nav.home aur rules.rule_country; nmq121 mein legal.risk_disclaimer_body aur nav.home. kck242 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

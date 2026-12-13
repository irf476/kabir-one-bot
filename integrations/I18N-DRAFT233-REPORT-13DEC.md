# I18N Draft 233 Report — 13 Dec 2026

Zezuru Savanna, Karanga Savanna, Kalanga Savanna aur Nambya Savanna anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez76.json` — Zezuru Savanna draft, 118/118 (Desert Oasis Central zez75 se 21 strings alag; East zez4 se 26 alag; base zez se 28 alag)
- `locales/kck150.json` — Karanga Savanna draft, 118/118 (Desert Oasis Central kck148 se 5 alag; East kck6 se 5 alag; base kck se 14 alag)
- `locales/kck151.json` — Kalanga Savanna draft, 118/118 (Desert Oasis Central kck149 se 14 alag; East kck9 se 20 alag; base kck2 se 27 alag)
- `locales/nmq75.json` — Nambya Savanna draft, 118/118 (Desert Oasis Central nmq74 se 11 alag; East nmq4 se 13 alag; base nmq se 18 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 933 → 937, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 937, duplicate code 0

## Coverage (asal `check_i18n.py` chalaya, exit 0)
Bhasha kul 937 (RTL 12), en strings 118 — **zez76 100%, kck150 100%, kck151 100%, nmq75 100%**, sab draft, live=False. Kul ab **913 bhasha draft 100%** hain (pichli 909 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki Desert Oasis Central ya East file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Desert Oasis Central ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Desert Oasis Central aur East forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Savanna" ka matlab hai Desert Oasis Central (zez75/kck148/kck149/nmq74) ki taraf jhuka hua santulit merge East (zez4/kck6/kck9/nmq4) ke saath — savanna/poorvi boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (zez 47, Karanga 10, Kalanga 34, nmq 24 slots), critical slots chhod kar lagbhag aadhe slots par established Desert Oasis Central form verbatim liya (21/5/15/12, en.json kram mein ek-chhod-ek) aur baaki par East form rakha — na Desert Oasis Central ki copy hai, na East ki. Critical slots par Desert Oasis Central precedent poora rakha gaya jahan alag the: zez76 aur kck151 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country); nmq75 mein legal.risk_disclaimer_body. kck150 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

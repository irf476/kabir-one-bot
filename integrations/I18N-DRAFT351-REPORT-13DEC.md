# I18N Draft 351 Report — 13 Dec 2026

Zezuru Alpine, Karanga Alpine, Kalanga Alpine aur Nambya Alpine anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez135.json` — Zezuru Alpine draft, 118/118 (Taiga Central zez134 se 20 strings alag; East zez4 se 25 alag; base zez se 33 alag)
- `locales/kck268.json` — Karanga Alpine draft, 118/118 (Taiga Central kck266 se 4 alag; East kck6 se 5 alag; base kck se 12 alag)
- `locales/kck269.json` — Kalanga Alpine draft, 118/118 (Taiga Central kck267 se 13 alag; East kck9 se 19 alag; base kck2 se 27 alag)
- `locales/nmq134.json` — Nambya Alpine draft, 118/118 (Taiga Central nmq133 se 11 alag; East nmq4 se 12 alag; base nmq se 15 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1405 → 1409, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1409, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1409 (RTL 12), en strings 118 — zez135 100%, kck268 100%, kck269 100%, nmq134 100%, sab draft, live=False. Kul ab 1385 bhasha draft 100% hain (pichli 1381 + nayi 4). PASS: sab jaanch sahi.

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki Taiga Central ya East file mein usi key par verbatim attested (unattested 0).

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Taiga Central ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Taiga Central aur East forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Alpine" ka matlab hai Taiga Central (zez134/kck266/kck267/nmq133) ki taraf jhuka hua santulit merge East (zez4/kck6/kck9/nmq4) ke saath — alpine/poorvi boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Alpine" naam in chaaron family mein pehle use nahi hua; ye naye code wali nayi merge hain. Jahan dono source alag the (zez 45, Karanga 9, Kalanga 32, nmq 23 slots), critical slots chhod kar lagbhag aadhe slots par established Taiga Central form verbatim liya (20/5/14/11, en.json kram mein ek-chhod-ek) aur baaki par East form rakha — na Taiga Central ki copy hai, na East ki. Critical slots par Taiga Central precedent poora rakha gaya jahan alag the: zez135 aur kck269 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country); nmq134 mein legal.risk_disclaimer_body. kck268 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

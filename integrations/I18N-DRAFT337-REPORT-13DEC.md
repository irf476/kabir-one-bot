# I18N Draft 337 Report — 13 Dec 2026

Zezuru Prairie, Karanga Prairie, Kalanga Prairie aur Nambya Prairie anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez128.json` — Zezuru Prairie draft, 118/118 (Meadow Central zez127 se 19 strings alag; East zez4 se 24 alag; base zez se 36 alag)
- `locales/kck254.json` — Karanga Prairie draft, 118/118 (Meadow Central kck252 se 5 alag; East kck6 se 5 alag; base kck se 12 alag)
- `locales/kck255.json` — Kalanga Prairie draft, 118/118 (Meadow Central kck253 se 14 alag; East kck9 se 19 alag; base kck2 se 29 alag)
- `locales/nmq127.json` — Nambya Prairie draft, 118/118 (Meadow Central nmq126 se 13 alag; East nmq4 se 13 alag; base nmq se 21 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1349 → 1353, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1353, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1353 (RTL 12), en strings 118 — zez128 100%, kck254 100%, kck255 100%, nmq127 100%, sab draft, live=False. Kul ab 1329 bhasha draft 100% hain (pichli 1325 + nayi 4). PASS: sab jaanch sahi.

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki Meadow Central ya East file mein usi key par verbatim attested (unattested 0).

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Meadow Central ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Meadow Central aur East forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Prairie" ka matlab hai Meadow Central (zez127/kck252/kck253/nmq126) ki taraf jhuka hua santulit merge East (zez4/kck6/kck9/nmq4) ke saath — prairie/poorvi boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Prairie" naam pehle zez116/kck230/kck231/nmq115 (aur us se pehle zez104/kck206/kck207/nmq103 aur zez88/kck174/kck175/nmq87) ke liye bhi use ho chuka hai; ye naye code wali alag merge hai, purani files se alag. Jahan dono source alag the (zez 43, Karanga 10, Kalanga 33, nmq 26 slots), critical slots chhod kar lagbhag aadhe slots par established Meadow Central form verbatim liya (19/5/14/12, en.json kram mein ek-chhod-ek) aur baaki par East form rakha — na Meadow Central ki copy hai, na East ki. Critical slots par Meadow Central precedent poora rakha gaya jahan alag the: zez128 aur kck255 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country); nmq127 mein legal.risk_disclaimer_body. kck254 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

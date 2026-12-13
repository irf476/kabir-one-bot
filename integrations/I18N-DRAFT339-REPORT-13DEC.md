# I18N Draft 339 Report — 13 Dec 2026

Zezuru Pampas, Karanga Pampas, Kalanga Pampas aur Nambya Pampas anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez129.json` — Zezuru Pampas draft, 118/118 (Prairie zez128 se 21 strings alag; West zez5 se 25 alag; base zez se 32 alag)
- `locales/kck256.json` — Karanga Pampas draft, 118/118 (Prairie kck254 se 6 alag; West kck8 se 6 alag; base kck se 7 alag)
- `locales/kck257.json` — Kalanga Pampas draft, 118/118 (Prairie kck255 se 16 alag; West kck11 se 20 alag; base kck2 se 24 alag)
- `locales/nmq128.json` — Nambya Pampas draft, 118/118 (Prairie nmq127 se 11 alag; West nmq5 se 13 alag; base nmq se 15 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1357 → 1361, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1361, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1361 (RTL 12), en strings 118 — zez129 100%, kck256 100%, kck257 100%, nmq128 100%, sab draft, live=False. Kul ab 1337 bhasha draft 100% hain (pichli 1333 + nayi 4). PASS: sab jaanch sahi.

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki Prairie ya West file mein usi key par verbatim attested (unattested 0).

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Prairie ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Prairie aur West forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Pampas" ka matlab hai Prairie (zez128/kck254/kck255/nmq127) ki taraf jhuka hua santulit merge West (zez5/kck8/kck11/nmq5) ke saath — pampas/paschimi boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Pampas" naam pehle zez117/kck232/kck233/nmq116 (aur us se pehle zez105/kck208/kck209/nmq104 aur zez89/kck176/kck177/nmq88) ke liye bhi use ho chuka hai; ye naye code wali alag merge hai, purani files se alag. Jahan dono source alag the (zez 46, Karanga 12, Kalanga 36, nmq 24 slots), critical slots chhod kar lagbhag aadhe slots par established Prairie form verbatim liya (20/6/15/11, en.json kram mein ek-chhod-ek) aur baaki par West form rakha — na Prairie ki copy hai, na West ki. Critical slots par Prairie precedent poora rakha gaya jahan alag the: zez129 aur kck257 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country); nmq128 mein legal.risk_disclaimer_body aur nav.home. kck256 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

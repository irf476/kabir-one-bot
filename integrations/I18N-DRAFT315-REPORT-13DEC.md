# I18N Draft 315 Report — 13 Dec 2026

Zezuru Pampas, Karanga Pampas, Kalanga Pampas aur Nambya Pampas anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez117.json` — Zezuru Pampas draft, 118/118 (Prairie zez116 se 21 strings alag; West zez5 se 26 alag; base zez se 30 alag)
- `locales/kck232.json` — Karanga Pampas draft, 118/118 (Prairie kck230 se 6 alag; West kck8 se 6 alag; base kck se 7 alag)
- `locales/kck233.json` — Kalanga Pampas draft, 118/118 (Prairie kck231 se 13 alag; West kck11 se 18 alag; base kck2 se 25 alag)
- `locales/nmq116.json` — Nambya Pampas draft, 118/118 (Prairie nmq115 se 12 alag; West nmq5 se 15 alag; base nmq se 18 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1261 → 1265, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1265, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1265 (RTL 12), en strings 118 — zez117 100%, kck232 100%, kck233 100%, nmq116 100%, sab draft, live=False. Kul ab 1241 bhasha draft 100% hain (pichli 1237 + nayi 4). PASS: sab jaanch sahi.

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki Prairie ya West file mein usi key par verbatim attested (unattested 0).

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Prairie ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Prairie aur West forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Pampas" ka matlab hai Prairie (zez116/kck230/kck231/nmq115) ki taraf jhuka hua santulit merge West (zez5/kck8/kck11/nmq5) ke saath — pampas/paschimi boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Pampas" naam pehle zez105/kck208/kck209/nmq104 (aur us se pehle zez89/kck176/kck177/nmq88) ke liye bhi use ho chuka hai; ye naye code wali alag merge hai, purani files se alag. Jahan dono source alag the (zez 47, Karanga 12, Kalanga 31, nmq 27 slots), critical slots chhod kar lagbhag aadhe slots par established Prairie form verbatim liya (21/6/13/13, en.json kram mein ek-chhod-ek) aur baaki par West form rakha — na Prairie ki copy hai, na West ki. Critical slots par Prairie precedent poora rakha gaya jahan alag the: zez117 aur kck233 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country); nmq116 mein legal.risk_disclaimer_body aur nav.home. kck232 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

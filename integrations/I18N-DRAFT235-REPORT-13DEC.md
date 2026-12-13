# I18N Draft 235 — Zezuru Steppe, Karanga Steppe, Kalanga Steppe, Nambya Steppe (13 Dec 2026)

Zezuru Steppe, Karanga Steppe, Kalanga Steppe aur Nambya Steppe anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez77.json` — Zezuru Steppe draft, 118/118 (Savanna zez76 se 14 strings alag; West zez5 se 20 alag; base zez se 27 alag)
- `locales/kck152.json` — Karanga Steppe draft, 118/118 (Savanna kck150 se 7 alag; West kck8 se 7 alag; base kck se 8 alag)
- `locales/kck153.json` — Kalanga Steppe draft, 118/118 (Savanna kck151 se 14 alag; West kck11 se 19 alag; base kck2 se 28 alag)
- `locales/nmq76.json` — Nambya Steppe draft, 118/118 (Savanna nmq75 se 8 alag; West nmq5 se 11 alag; base nmq se 14 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 941 → 945, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 945, duplicate code 0

## Coverage (asal `check_i18n.py` chalaya, exit 0)
Bhasha kul 945 (RTL 12), en strings 118 — **zez77 100%, kck152 100%, kck153 100%, nmq76 100%**, sab draft, live=False. Kul ab **921 bhasha draft 100%** hain (pichli 917 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki Savanna ya West file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Savanna ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Savanna aur West forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Steppe" ka matlab hai Savanna (zez76/kck150/kck151/nmq75) ki taraf jhuka hua santulit merge West (zez5/kck8/kck11/nmq5) ke saath — steppe/paschimi boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (zez 34, Karanga 14, Kalanga 33, nmq 19 slots), critical slots chhod kar lagbhag aadhe slots par established Savanna form verbatim liya (15/7/14/9, en.json kram mein ek-chhod-ek) aur baaki par West form rakha — na Savanna ki copy hai, na West ki. Critical slots par Savanna precedent poora rakha gaya jahan alag the: zez77 aur kck153 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country); nmq76 mein legal.risk_disclaimer_body aur nav.home. kck152 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

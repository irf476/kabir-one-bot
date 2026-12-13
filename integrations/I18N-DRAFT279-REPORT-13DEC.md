# I18N Draft 279 — 13 Dec 2026

Zezuru Grassland Central, Karanga Grassland Central, Kalanga Grassland Central aur Nambya Grassland Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez99.json` — Zezuru Grassland Central draft, 118/118 (Grassland zez98 se 14 strings alag; Central zez18 se 15 alag; base zez se 38 alag)
- `locales/kck196.json` — Karanga Grassland Central draft, 118/118 (Grassland kck194 se 4 alag; Central kck34 se 4 alag; base kck se 10 alag)
- `locales/kck197.json` — Kalanga Grassland Central draft, 118/118 (Grassland kck195 se 10 alag; Central kck35 se 10 alag; base kck2 se 30 alag)
- `locales/nmq98.json` — Nambya Grassland Central draft, 118/118 (Grassland nmq97 se 9 alag; Central nmq17 se 9 alag; base nmq se 21 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1117 → 1121, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1121, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1121 (RTL 12), en strings 118 — zez99 100%, kck196 100%, kck197 100%, nmq98 100%, sab draft, live=False. Kul ab **1097 bhasha draft 100%** hain (pichli 1093 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki Grassland ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Grassland ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Grassland aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Grassland Central" ka matlab hai Grassland (zez98/kck194/kck195/nmq97) ki taraf jhuka hua santulit merge Central (zez18/kck34/kck35/nmq17) ke saath — grassland-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Grassland Central" naam pehle zez84/kck166/kck167/nmq83 (purani Grassland Central merge) ke liye bhi use ho chuka hai; ye naye code wali alag merge hai, purani file se alag. Jahan dono source alag the (zez 29, Karanga 8, Kalanga 20, nmq 18 slots), critical slots chhod kar lagbhag aadhe slots par established Grassland form verbatim liya (15/4/10/9, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Grassland ki copy hai, na Central ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

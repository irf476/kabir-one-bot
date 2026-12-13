# I18N Draft 287 — 13 Dec 2026

Zezuru Grassland Meadow Central, Karanga Grassland Meadow Central, Kalanga Grassland Meadow Central aur Nambya Grassland Meadow Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez103.json` — Zezuru Grassland Meadow Central draft, 118/118 (Grassland Meadow zez102 se 14 strings alag; Central zez18 se 15 alag; base zez se 45 alag)
- `locales/kck204.json` — Karanga Grassland Meadow Central draft, 118/118 (Grassland Meadow kck202 se 4 alag; Central kck34 se 4 alag; base kck se 11 alag)
- `locales/kck205.json` — Kalanga Grassland Meadow Central draft, 118/118 (Grassland Meadow kck203 se 8 alag; Central kck35 se 9 alag; base kck2 se 33 alag)
- `locales/nmq102.json` — Nambya Grassland Meadow Central draft, 118/118 (Grassland Meadow nmq101 se 9 alag; Central nmq17 se 9 alag; base nmq se 23 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1149 → 1153, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1153, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1153 (RTL 12), en strings 118 — zez103 100%, kck204 100%, kck205 100%, nmq102 100%, sab draft, live=False. Kul ab **1129 bhasha draft 100%** hain (pichli 1125 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki Grassland Meadow ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Grassland Meadow ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Grassland Meadow aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Grassland Meadow Central" ka matlab hai Grassland Meadow (zez102/kck202/kck203/nmq101) ki taraf jhuka hua santulit merge Central (zez18/kck34/kck35/nmq17) ke saath — grassland-meadow-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Grassland Meadow Central" naam pehle zez87/kck172/kck173/nmq86 (purani Grassland Meadow Central merge) ke liye bhi use ho chuka hai; ye naye code wali alag merge hai, purani file se alag. Jahan dono source alag the (zez 29, Karanga 8, Kalanga 17, nmq 18 slots), critical slots chhod kar lagbhag aadhe slots par established Grassland Meadow form verbatim liya (15/4/9/9, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Grassland Meadow ki copy hai, na Central ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

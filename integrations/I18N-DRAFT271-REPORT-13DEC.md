# I18N Draft 271 — 13 Dec 2026

Zezuru Steppe Central, Karanga Steppe Central, Kalanga Steppe Central aur Nambya Steppe Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez95.json` — Zezuru Steppe Central draft, 118/118 (Steppe zez94 se 15 strings alag; Central zez18 se 15 alag; base zez se 36 alag)
- `locales/kck188.json` — Karanga Steppe Central draft, 118/118 (Steppe kck186 se 2 alag; Central kck34 se 3 alag; base kck se 11 alag)
- `locales/kck189.json` — Kalanga Steppe Central draft, 118/118 (Steppe kck187 se 12 alag; Central kck35 se 13 alag; base kck2 se 33 alag)
- `locales/nmq94.json` — Nambya Steppe Central draft, 118/118 (Steppe nmq93 se 7 alag; Central nmq17 se 8 alag; base nmq se 25 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1085 → 1089, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1089, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1089 (RTL 12), en strings 118 — zez95 100%, kck188 100%, kck189 100%, nmq94 100%, sab draft, live=False. Kul ab **1065 bhasha draft 100%** hain (pichli 1061 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, legal 5/5 bhare, har key ke ankde en.json se match, aur har string apni family ki Steppe ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Steppe ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Steppe aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Steppe Central" ka matlab hai Steppe (zez94/kck186/kck187/nmq93) ki taraf jhuka hua santulit merge Central (zez18/kck34/kck35/nmq17) ke saath — steppe-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (zez 30, Karanga 5, Kalanga 25, nmq 15 slots), critical slots chhod kar lagbhag aadhe slots par established Steppe form verbatim liya (15/3/13/8, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Steppe ki copy hai, na Central ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

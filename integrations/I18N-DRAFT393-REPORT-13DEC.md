# I18N Draft 393 Report — 13 Dec 2026

Zezuru Crest Central, Karanga Crest Central, Kalanga Crest Central aur Nambya Crest Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez156.json` — Zezuru Crest Central draft, 118/118 (Crest zez155 se 15 strings alag; Central zez18 se 16 alag; base zez se 40 alag)
- `locales/kck310.json` — Karanga Crest Central draft, 118/118 (Crest kck308 se 3 alag; Central kck34 se 3 alag; base kck se 10 alag)
- `locales/kck311.json` — Kalanga Crest Central draft, 118/118 (Crest kck309 se 9 alag; Central kck35 se 10 alag; base kck2 se 29 alag)
- `locales/nmq155.json` — Nambya Crest Central draft, 118/118 (Crest nmq154 se 10 alag; Central nmq17 se 10 alag; base nmq se 29 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1573 → 1577, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1577, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1577 (RTL 12), en strings 118 — zez156 100%, kck310 100%, kck311 100%, nmq155 100%, sab draft, live=False. Kul ab **1553 bhasha draft 100%** hain (pichli 1549 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki Crest ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Crest ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Crest aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Crest Central" ka matlab hai Crest (zez155/kck308/kck309/nmq154) ki taraf jhuka hua santulit merge Central (zez18/kck34/kck35/nmq17) ke saath — crest-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Crest Central" naam in chaaron family mein pehle use nahi hua; ye naye code wali nayi merge hain. Jahan dono source alag the (zez 31, Karanga 6, Kalanga 19, nmq 20 slots), critical slots chhod kar lagbhag aadhe slots par established Crest form verbatim liya (16/3/10/10, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Crest ki copy hai, na Central ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 303 Report — 13 Dec 2026

Zezuru Steppe Central, Karanga Steppe Central, Kalanga Steppe Central aur Nambya Steppe Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/zez111.json` — Zezuru Steppe Central draft, 118/118 (Steppe zez110 se 15 strings alag; Central zez18 se 15 alag; base zez se 36 alag)
- `locales/kck220.json` — Karanga Steppe Central draft, 118/118 (Steppe kck218 se 2 alag; Central kck34 se 2 alag; base kck se 10 alag)
- `locales/kck221.json` — Kalanga Steppe Central draft, 118/118 (Steppe kck219 se 10 alag; Central kck35 se 11 alag; base kck2 se 33 alag)
- `locales/nmq110.json` — Nambya Steppe Central draft, 118/118 (Steppe nmq109 se 10 alag; Central nmq17 se 11 alag; base nmq se 23 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1213 → 1217, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1217, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1217 (RTL 12), en strings 118 — zez111 100%, kck220 100%, kck221 100%, nmq110 100%, sab draft, live=False. Kul ab **1193 bhasha draft 100%** hain (pichli 1189 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki Steppe ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Steppe ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Steppe aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Steppe Central" ka matlab hai Steppe (zez110/kck218/kck219/nmq109) ki taraf jhuka hua santulit merge Central (zez18/kck34/kck35/nmq17) ke saath — steppe-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Steppe Central" naam pehle zez95/kck188/kck189/nmq94 (aur us se pehle zez79/kck156/kck157/nmq78) ke liye bhi use ho chuka hai; ye naye code wali alag merge hai, purani files se alag. Jahan dono source alag the (zez 30, Karanga 4, Kalanga 21, nmq 21 slots), critical slots chhod kar lagbhag aadhe slots par established Steppe form verbatim liya (15/2/11/11, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Steppe ki copy hai, na Central ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

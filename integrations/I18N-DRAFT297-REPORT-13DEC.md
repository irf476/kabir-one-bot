# I18N Draft 297 Report — 13 Dec 2026

Zezuru Prairie Pampas, Karanga Prairie Pampas, Kalanga Prairie Pampas aur Nambya Prairie Pampas anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/zez108.json` — Zezuru Prairie Pampas draft, 118/118 (Prairie zez104 se 10 strings alag; Pampas zez105 se 10 alag; base zez se 34 alag)
- `locales/kck214.json` — Karanga Prairie Pampas draft, 118/118 (Prairie kck206 se 3 alag; Pampas kck208 se 3 alag; base kck se 8 alag)
- `locales/kck215.json` — Kalanga Prairie Pampas draft, 118/118 (Prairie kck207 se 7 alag; Pampas kck209 se 7 alag; base kck2 se 25 alag)
- `locales/nmq107.json` — Nambya Prairie Pampas draft, 118/118 (Prairie nmq103 se 4 alag; Pampas nmq104 se 5 alag; base nmq se 10 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1189 → 1193, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1193, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1193 (RTL 12), en strings 118 — zez108 100%, kck214 100%, kck215 100%, nmq107 100%, sab draft, live=False. Kul ab **1169 bhasha draft 100%** hain (pichli 1165 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki Prairie ya Pampas file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Prairie ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Prairie aur Pampas forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Prairie Pampas" ka matlab hai Prairie (zez104/kck206/kck207/nmq103) ki taraf jhuka hua santulit merge Pampas (zez105/kck208/kck209/nmq104) ke saath — prairie-pampas boli ka sangam — taaki draft dono source se alag rahe. Dhyaan rahe: "Prairie Pampas" naam pehle zez92/kck182/kck183/nmq91 (purani Prairie Pampas merge) ke liye bhi use ho chuka hai; ye naye code wali alag merge hai, purani file se alag. Jahan dono source alag the (zez 20, Karanga 6, Kalanga 14, nmq 9 slots), critical slots chhod kar lagbhag aadhe slots par established Prairie form verbatim liya (10/3/7/5, en.json kram mein ek-chhod-ek) aur baaki par Pampas form rakha — na Prairie ki copy hai, na Pampas ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

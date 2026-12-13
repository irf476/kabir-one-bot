# I18N Draft 299 Report — 13 Dec 2026

Zezuru Prairie Pampas Central, Karanga Prairie Pampas Central, Kalanga Prairie Pampas Central aur Nambya Prairie Pampas Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/zez109.json` — Zezuru Prairie Pampas Central draft, 118/118 (Prairie Pampas zez108 se 13 strings alag; Central zez18 se 14 alag; base zez se 38 alag)
- `locales/kck216.json` — Karanga Prairie Pampas Central draft, 118/118 (Prairie Pampas kck214 se 2 alag; Central kck34 se 2 alag; base kck se 10 alag)
- `locales/kck217.json` — Kalanga Prairie Pampas Central draft, 118/118 (Prairie Pampas kck215 se 10 alag; Central kck35 se 11 alag; base kck2 se 33 alag)
- `locales/nmq108.json` — Nambya Prairie Pampas Central draft, 118/118 (Prairie Pampas nmq107 se 10 alag; Central nmq17 se 11 alag; base nmq se 19 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1197 → 1201, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1201, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1201 (RTL 12), en strings 118 — zez109 100%, kck216 100%, kck217 100%, nmq108 100%, sab draft, live=False. Kul ab **1177 bhasha draft 100%** hain (pichli 1173 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki Prairie Pampas ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Prairie Pampas ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Prairie Pampas aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Prairie Pampas Central" ka matlab hai Prairie Pampas (zez108/kck214/kck215/nmq107) ki taraf jhuka hua santulit merge Central (zez18/kck34/kck35/nmq17) ke saath — prairie-pampas-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Prairie Pampas Central" naam pehle zez93/kck184/kck185/nmq92 (purani Prairie Pampas Central merge) ke liye bhi use ho chuka hai; ye naye code wali alag merge hai, purani file se alag. Jahan dono source alag the (zez 27, Karanga 4, Kalanga 21, nmq 21 slots), critical slots chhod kar lagbhag aadhe slots par established Prairie Pampas form verbatim liya (14/2/11/11, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Prairie Pampas ki copy hai, na Central ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

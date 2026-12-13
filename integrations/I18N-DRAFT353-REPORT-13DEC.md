# I18N Draft 353 Report — 13 Dec 2026

Zezuru Alpine Central, Karanga Alpine Central, Kalanga Alpine Central aur Nambya Alpine Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez136.json` — Zezuru Alpine Central draft, 118/118 (Alpine zez135 se 14 strings alag; Central zez18 se 14 alag; base zez se 44 alag)
- `locales/kck270.json` — Karanga Alpine Central draft, 118/118 (Alpine kck268 se 1 alag; Central kck34 se 2 alag; base kck se 11 alag)
- `locales/kck271.json` — Kalanga Alpine Central draft, 118/118 (Alpine kck269 se 11 alag; Central kck35 se 11 alag; base kck2 se 33 alag)
- `locales/nmq135.json` — Nambya Alpine Central draft, 118/118 (Alpine nmq134 se 8 alag; Central nmq17 se 9 alag; base nmq se 21 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1413 → 1417, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1417, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1417 (RTL 12), en strings 118 — zez136 100%, kck270 100%, kck271 100%, nmq135 100%, sab draft, live=False. Kul ab 1393 bhasha draft 100% hain (pichli 1389 + nayi 4). PASS: sab jaanch sahi.

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki Alpine ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Alpine ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Alpine aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Alpine Central" ka matlab hai Alpine (zez135/kck268/kck269/nmq134) ki taraf jhuka hua santulit merge Central (zez18/kck34/kck35/nmq17) ke saath — alpine-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Alpine Central" naam in chaaron family mein pehle use nahi hua; ye naye code wali nayi merge hain. Jahan dono source alag the (zez 28, Karanga 3, Kalanga 22, nmq 17 slots), critical slots chhod kar lagbhag aadhe slots par established Alpine form verbatim liya (14/2/11/9, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Alpine ki copy hai, na Central ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

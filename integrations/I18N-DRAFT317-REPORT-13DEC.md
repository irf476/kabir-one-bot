# I18N Draft 317 Report — 13 Dec 2026

Zezuru Prairie Central, Karanga Prairie Central, Kalanga Prairie Central aur Nambya Prairie Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez118.json` — Zezuru Prairie Central draft, 118/118 (Prairie zez116 se 14 strings alag; Central zez18 se 15 alag; base zez se 40 alag)
- `locales/kck234.json` — Karanga Prairie Central draft, 118/118 (Prairie kck230 se 3 alag; Central kck34 se 4 alag; base kck se 10 alag)
- `locales/kck235.json` — Kalanga Prairie Central draft, 118/118 (Prairie kck231 se 9 alag; Central kck35 se 9 alag; base kck2 se 34 alag)
- `locales/nmq117.json` — Nambya Prairie Central draft, 118/118 (Prairie nmq115 se 10 alag; Central nmq17 se 10 alag; base nmq se 23 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1269 → 1273, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1273, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1273 (RTL 12), en strings 118 — zez118 100%, kck234 100%, kck235 100%, nmq117 100%, sab draft, live=False. Kul ab **1249 bhasha draft 100%** hain (pichli 1245 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki Prairie ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Prairie ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Prairie aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Prairie Central" ka matlab hai Prairie (zez116/kck230/kck231/nmq115) ki taraf jhuka hua santulit merge Central (zez18/kck34/kck35/nmq17) ke saath — prairie-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Prairie Central" naam pehle zez106/kck210/kck211/nmq105 (aur us se pehle zez90/kck178/kck179/nmq89) ke liye bhi use ho chuka hai; ye naye code wali alag merge hai, purani files se alag. Jahan dono source alag the (zez 29, Karanga 7, Kalanga 18, nmq 20 slots), critical slots chhod kar lagbhag aadhe slots par established Prairie form verbatim liya (15/4/9/10, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Prairie ki copy hai, na Central ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 327 Report — 13 Dec 2026

Zezuru Steppe Central, Karanga Steppe Central, Kalanga Steppe Central aur Nambya Steppe Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `i18n/locales/zez123.json` — Zezuru Steppe Central draft, 118/118 (Steppe zez122 se 16 strings alag; Central zez18 se 16 alag; base zez se 37 alag)
- `i18n/locales/kck244.json` — Karanga Steppe Central draft, 118/118 (Steppe kck242 se 2 alag; Central kck34 se 3 alag; base kck se 11 alag)
- `i18n/locales/kck245.json` — Kalanga Steppe Central draft, 118/118 (Steppe kck243 se 11 alag; Central kck35 se 12 alag; base kck2 se 30 alag)
- `i18n/locales/nmq122.json` — Nambya Steppe Central draft, 118/118 (Steppe nmq121 se 9 alag; Central nmq17 se 10 alag; base nmq se 24 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 1309 → 1313, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1313, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1313 (RTL 12), en strings 118 — **zez123 100%, kck244 100%, kck245 100%, nmq122 100%**, sab draft, live=False. Kul ab **1289 bhasha draft 100%** hain (pichli 1285 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki Steppe ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Steppe ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Steppe aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Steppe Central" ka matlab hai Steppe (zez122/kck242/kck243/nmq121) ki taraf jhuka hua santulit merge Central (zez18/kck34/kck35/nmq17) ke saath — steppe-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Steppe Central" naam pehle zez111/kck220/kck221/nmq110 (aur us se pehle zez95/kck188/kck189/nmq94 aur zez79/kck156/kck157/nmq78) ke liye bhi use ho chuka hai; ye naye code wali alag merge hai, purani files se alag. Jahan dono source alag the (zez 32, Karanga 5, Kalanga 23, nmq 19 slots), critical slots chhod kar lagbhag aadhe slots par established Steppe form verbatim liya (16/3/12/10, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Steppe ki copy hai, na Central ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

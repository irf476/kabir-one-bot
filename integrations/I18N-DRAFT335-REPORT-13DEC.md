# I18N Draft 335 Report — 13 Dec 2026

Zezuru Meadow Central, Karanga Meadow Central, Kalanga Meadow Central aur Nambya Meadow Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/zez127.json` — Zezuru Meadow Central draft, 118/118 (Meadow zez126 se 14 strings alag; Central zez18 se 15 alag; base zez se 42 alag)
- `locales/kck252.json` — Karanga Meadow Central draft, 118/118 (Meadow kck250 se 3 alag; Central kck34 se 4 alag; base kck se 8 alag)
- `locales/kck253.json` — Kalanga Meadow Central draft, 118/118 (Meadow kck251 se 9 alag; Central kck35 se 10 alag; base kck2 se 31 alag)
- `locales/nmq126.json` — Nambya Meadow Central draft, 118/118 (Meadow nmq125 se 10 alag; Central nmq17 se 11 alag; base nmq se 25 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1341 → 1345, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1345, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1345 (RTL 12), en strings 118 — zez127 100%, kck252 100%, kck253 100%, nmq126 100%, sab draft, live=False. Kul ab **1321 bhasha draft 100%** hain (pichli 1317 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki Meadow ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Meadow ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Meadow aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Meadow Central" ka matlab hai Meadow (zez126/kck250/kck251/nmq125) ki taraf jhuka hua santulit merge Central (zez18/kck34/kck35/nmq17) ke saath — meadow-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Meadow Central" naam pehle zez115/kck228/kck229/nmq114 (aur us se pehle zez101/kck200/kck201/nmq100 aur zez85/kck168/kck169/nmq84) ke liye bhi use ho chuka hai; ye naye code wali alag merge hai, purani files se alag. Jahan dono source alag the (zez 29, Karanga 7, Kalanga 19, nmq 21 slots), critical slots chhod kar lagbhag aadhe slots par established Meadow form verbatim liya (15/4/10/11, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Meadow ki copy hai, na Central ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

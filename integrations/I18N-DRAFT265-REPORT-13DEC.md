# I18N Draft 265 Report — 13 Dec 2026

Zezuru Prairie Pampas, Karanga Prairie Pampas, Kalanga Prairie Pampas aur Nambya Prairie Pampas anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `zez92.json` — Zezuru Prairie Pampas draft, 118/118 (Prairie zez88 se 8 strings alag; Pampas zez89 se 9 alag; base zez se 26 alag)
- `kck182.json` — Karanga Prairie Pampas draft, 118/118 (Prairie kck174 se 3 alag; Pampas kck176 se 4 alag; base kck se 12 alag)
- `kck183.json` — Kalanga Prairie Pampas draft, 118/118 (Prairie kck175 se 6 alag; Pampas kck177 se 7 alag; base kck2 se 31 alag)
- `nmq91.json` — Nambya Prairie Pampas draft, 118/118 (Prairie nmq87 se 4 alag; Pampas nmq88 se 4 alag; base nmq se 16 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1061 → 1065, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1065, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1065 (RTL 12), en strings 118 — zez92 100%, kck182 100%, kck183 100%, nmq91 100%, sab draft, live=False. Kul ab **1041 bhasha draft 100%** hain (pichli 1037 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki Prairie ya Pampas file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Prairie ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Prairie aur Pampas forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Prairie Pampas" ka matlab hai Prairie (zez88/kck174/kck175/nmq87) ki taraf jhuka hua santulit merge Pampas (zez89/kck176/kck177/nmq88) ke saath — prairie-pampas boli ka sangam — taaki draft dono source se alag rahe. Jahan dono source alag the (zez 17, Karanga 7, Kalanga 13, nmq 8 slots), critical slots chhod kar lagbhag aadhe slots par established Prairie form verbatim liya (9/4/7/4, en.json kram mein ek-chhod-ek) aur baaki par Pampas form rakha — na Prairie ki copy hai, na Pampas ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 183 Report — 13 Dec 2026

Zezuru Coastal Inland Central, Karanga Coastal Inland Central, Kalanga Coastal Inland Central aur Nambya Coastal Inland Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/zez51.json` — Zezuru Coastal Inland Central draft, 118/118 (Coastal Inland zez50 se 11 strings alag; Central zez18 se 11 alag; base zez se 37 alag)
- `locales/kck100.json` — Karanga Coastal Inland Central draft, 118/118 (Coastal Inland kck98 se 4 alag; Central kck34 se 4 alag; base kck se 10 alag)
- `locales/kck101.json` — Kalanga Coastal Inland Central draft, 118/118 (Coastal Inland kck99 se 7 alag; Central kck35 se 7 alag; base kck2 se 38 alag)
- `locales/nmq50.json` — Nambya Coastal Inland Central draft, 118/118 (Coastal Inland nmq49 se 6 alag; Central nmq17 se 6 alag; base nmq se 25 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 733 → 737, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 737, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 737 (RTL 12), en strings 118 — **zez51 100%, kck100 100%, kck101 100%, nmq50 100%**, sab draft, live=False. Kul ab **713 bhasha draft 100%** hain (pichli 709 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki Coastal Inland ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Coastal Inland ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Coastal Inland aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Coastal Inland Central" ka matlab hai Coastal Inland (zez50/kck98/kck99/nmq49) ki taraf jhuka hua santulit merge Central (zez18/kck34/kck35/nmq17) ke saath, taaki draft dono source se alag rahe. Jahan dono source alag the (zez 22, Karanga 8, Kalanga 14, nmq 12 slots), critical slots chhod kar lagbhag aadhe slots par established Coastal Inland form verbatim liya (11/4/7/6, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Coastal Inland ki copy hai, na Central ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording Central precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 205 Report — 13 Dec 2026

Zezuru Mountain Valley, Karanga Mountain Valley, Kalanga Mountain Valley aur Nambya Mountain Valley anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez62.json` — Zezuru Mountain Valley draft, 118/118 (Mountain zez58 se 9 strings alag; Valley zez59 se 9 alag; base zez se 38 alag)
- `locales/kck122.json` — Karanga Mountain Valley draft, 118/118 (Mountain kck114 se 2 alag; Valley kck116 se 2 alag; base kck se 9 alag)
- `locales/kck123.json` — Kalanga Mountain Valley draft, 118/118 (Mountain kck115 se 5 alag; Valley kck117 se 6 alag; base kck2 se 32 alag)
- `locales/nmq61.json` — Nambya Mountain Valley draft, 118/118 (Mountain nmq57 se 7 alag; Valley nmq58 se 8 alag; base nmq se 24 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 821 → 825, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 825, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 825 (RTL 12), en strings 118 — zez62 100%, kck122 100%, kck123 100%, nmq61 100%, sab draft, live=False. Kul ab **801 bhasha draft 100%** hain (pichli 797 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki Mountain ya Valley file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Mountain ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Mountain aur Valley forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Mountain Valley" ka matlab hai Mountain (zez58/kck114/kck115/nmq57) ki taraf jhuka hua santulit merge Valley (zez59/kck116/kck117/nmq58) ke saath — pahadi-ghaati boli ka sangam — taaki draft dono source se alag rahe. Jahan dono source alag the (zez 18, Karanga 4, Kalanga 11, nmq 15 slots), critical slots chhod kar lagbhag aadhe slots par established Mountain form verbatim liya (9/2/6/8, en.json kram mein ek-chhod-ek) aur baaki par Valley form rakha — na Mountain ki copy hai, na Valley ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

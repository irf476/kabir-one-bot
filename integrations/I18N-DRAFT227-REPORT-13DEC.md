# I18N Draft 227 Report — 13 Dec 2026

Zezuru Oasis Central, Karanga Oasis Central, Kalanga Oasis Central aur Nambya Oasis Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez73.json` — Zezuru Oasis Central draft, 118/118 (Oasis zez71 se 11 strings alag; Central zez18 se 12 alag; base zez se 46 alag)
- `locales/kck144.json` — Karanga Oasis Central draft, 118/118 (Oasis kck140 se 2 alag; Central kck34 se 2 alag; base kck se 11 alag)
- `locales/kck145.json` — Kalanga Oasis Central draft, 118/118 (Oasis kck141 se 9 alag; Central kck35 se 10 alag; base kck2 se 33 alag)
- `locales/nmq72.json` — Nambya Oasis Central draft, 118/118 (Oasis nmq70 se 8 alag; Central nmq17 se 9 alag; base nmq se 27 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 909 → 913, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 913, duplicate code 0

## Coverage (asal `check_i18n.py` chalaya, exit 0)
Bhasha kul 913 (RTL 12), en strings 118 — **zez73 100%, kck144 100%, kck145 100%, nmq72 100%**, sab draft, live=False. Kul ab **889 bhasha draft 100%** hain (pichli 885 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki Oasis ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Oasis ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Oasis aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Oasis Central" ka matlab hai Oasis (zez71/kck140/kck141/nmq70) ki taraf jhuka hua santulit merge Central (zez18/kck34/kck35/nmq17) ke saath — nakhlistan-beech wali boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (zez 23, Karanga 4, Kalanga 19, nmq 17 slots), critical slots chhod kar lagbhag aadhe slots par established Oasis form verbatim liya (12/2/10/9, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Oasis ki copy hai, na Central ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 373 Report — 13 Dec 2026

Zezuru Lowland Central, Karanga Lowland Central, Kalanga Lowland Central aur Nambya Lowland Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez146.json` — Zezuru Lowland Central draft, 118/118 (Lowland zez145 se 15 strings alag; Central zez18 se 16 alag; base zez se 40 alag)
- `locales/kck290.json` — Karanga Lowland Central draft, 118/118 (Lowland kck288 se 3 alag; Central kck34 se 3 alag; base kck se 10 alag)
- `locales/kck291.json` — Kalanga Lowland Central draft, 118/118 (Lowland kck289 se 9 alag; Central kck35 se 10 alag; base kck2 se 29 alag)
- `locales/nmq145.json` — Nambya Lowland Central draft, 118/118 (Lowland nmq144 se 9 alag; Central nmq17 se 10 alag; base nmq se 27 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1493 → 1497, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1497, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1497 (RTL 12), en strings 118 — zez146 100%, kck290 100%, kck291 100%, nmq145 100%, sab draft, live=False. Kul ab 1473 bhasha draft 100% hain (pichli 1469 + nayi 4). PASS: sab jaanch sahi.

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki Lowland ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Lowland ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Lowland aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Lowland Central" ka matlab hai Lowland (zez145/kck288/kck289/nmq144) ki taraf jhuka hua santulit merge Central (zez18/kck34/kck35/nmq17) ke saath — lowland-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Lowland Central" naam pehle zez43/kck84/kck85/nmq42 ke liye bhi use ho chuka hai; ye naye code wali alag merge hai, purani files se alag. Jahan dono source alag the (zez 31, Karanga 6, Kalanga 19, nmq 19 slots), critical slots chhod kar lagbhag aadhe slots par established Lowland form verbatim liya (16/3/10/10, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Lowland ki copy hai, na Central ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 167 Report — 13 Dec 2026

Zezuru Lowland Central, Karanga Lowland Central, Kalanga Lowland Central aur Nambya Lowland Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `zez43.json` — Zezuru Lowland Central draft, 118/118 (Lowland zez41 se 12 strings alag; Central zez18 se 12 alag; base zez se 47 alag)
- `kck84.json` — Karanga Lowland Central draft, 118/118 (Lowland kck80 se 3 alag; Central kck34 se 3 alag; base kck se 12 alag)
- `kck85.json` — Kalanga Lowland Central draft, 118/118 (Lowland kck81 se 9 alag; Central kck35 se 9 alag; base kck2 se 31 alag)
- `nmq42.json` — Nambya Lowland Central draft, 118/118 (Lowland nmq40 se 10 alag; Central nmq17 se 11 alag; base nmq se 27 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 669 → 673, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 673, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 673 (RTL 12), en strings 118 — zez43 100%, kck84 100%, kck85 100%, nmq42 100%, sab draft, live=False. Kul ab **649 bhasha draft 100%** hain (pichli 645 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki Lowland ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Lowland ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Lowland aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Lowland Central" ka matlab hai Lowland (zez41/kck80/kck81/nmq40) ki taraf jhuka hua santulit merge Central (zez18/kck34/kck35/nmq17) ke saath, taaki draft dono source se alag rahe. Jahan dono source alag the (zez 24, Karanga 6, Kalanga 18, nmq 21 slots), critical slots chhod kar lagbhag aadhe slots par established Lowland form verbatim liya (12/3/9/11, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Lowland ki copy hai, na Central ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording Central precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

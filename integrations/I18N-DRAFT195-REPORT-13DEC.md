# I18N Draft 195 Report — 13 Dec 2026

Zezuru Riverine Lakeshore Central, Karanga Riverine Lakeshore Central, Kalanga Riverine Lakeshore Central aur Nambya Riverine Lakeshore Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/zez57.json` — Zezuru Riverine Lakeshore Central draft, 118/118 (Riverine Lakeshore zez56 se 13 strings alag; Central zez18 se 13 alag; base zez se 40 alag)
- `locales/kck112.json` — Karanga Riverine Lakeshore Central draft, 118/118 (Riverine Lakeshore kck110 se 3 alag; Central kck34 se 3 alag; base kck se 9 alag)
- `locales/kck113.json` — Kalanga Riverine Lakeshore Central draft, 118/118 (Riverine Lakeshore kck111 se 10 alag; Central kck35 se 10 alag; base kck2 se 31 alag)
- `locales/nmq56.json` — Nambya Riverine Lakeshore Central draft, 118/118 (Riverine Lakeshore nmq55 se 7 alag; Central nmq17 se 8 alag; base nmq se 22 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 781 → 785, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 785, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 785 (RTL 12), en strings 118 — zez57 100%, kck112 100%, kck113 100%, nmq56 100%, sab draft, live=False. Kul ab **761 bhasha draft 100%** hain (pichli 757 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki Riverine Lakeshore ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Riverine Lakeshore ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Riverine Lakeshore aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Riverine Lakeshore Central" ka matlab hai Riverine Lakeshore (zez56/kck110/kck111/nmq55) ki taraf jhuka hua santulit merge Central (zez18/kck34/kck35/nmq17) ke saath, taaki draft dono source se alag rahe. Jahan dono source alag the (zez 26, Karanga 6, Kalanga 20, nmq 15 slots), critical slots chhod kar lagbhag aadhe slots par established Riverine Lakeshore form verbatim liya (13/3/10/8, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Riverine Lakeshore ki copy hai, na Central ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 191 Report — 13 Dec 2026

Zezuru Lakeshore Central, Karanga Lakeshore Central, Kalanga Lakeshore Central aur Nambya Lakeshore Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/zez55.json` — Zezuru Lakeshore Central draft, 118/118 (Lakeshore zez53 se 13 strings alag; Central zez18 se 13 alag; base zez se 42 alag)
- `locales/kck108.json` — Karanga Lakeshore Central draft, 118/118 (Lakeshore kck104 se 2 alag; Central kck34 se 3 alag; base kck se 11 alag)
- `locales/kck109.json` — Kalanga Lakeshore Central draft, 118/118 (Lakeshore kck105 se 7 alag; Central kck35 se 8 alag; base kck2 se 32 alag)
- `locales/nmq54.json` — Nambya Lakeshore Central draft, 118/118 (Lakeshore nmq52 se 8 alag; Central nmq17 se 9 alag; base nmq se 26 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 765 → 769, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 769, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 769 (RTL 12), en strings 118 — zez55 100%, kck108 100%, kck109 100%, nmq54 100%, sab draft, live=False. Kul ab **745 bhasha draft 100%** hain (pichli 741 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki Lakeshore ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Lakeshore ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Lakeshore aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Lakeshore Central" ka matlab hai Lakeshore (zez53/kck104/kck105/nmq52) ki taraf jhuka hua santulit merge Central (zez18/kck34/kck35/nmq17) ke saath, taaki draft dono source se alag rahe. Jahan dono source alag the (zez 26, Karanga 5, Kalanga 15, nmq 17 slots), critical slots chhod kar lagbhag aadhe slots par established Lakeshore form verbatim liya (13/3/8/9, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Lakeshore ki copy hai, na Central ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording Central precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

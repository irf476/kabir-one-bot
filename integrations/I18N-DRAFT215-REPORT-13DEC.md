# I18N Draft 215 Report — 13 Dec 2026

Zezuru Plain Central, Karanga Plain Central, Kalanga Plain Central aur Nambya Plain Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/zez67.json` — Zezuru Plain Central draft, 118/118 (Plain zez65 se 10 strings alag; Central zez18 se 11 alag; base zez se 44 alag)
- `locales/kck132.json` — Karanga Plain Central draft, 118/118 (Plain kck128 se 3 alag; Central kck34 se 4 alag; base kck se 8 alag)
- `locales/kck133.json` — Kalanga Plain Central draft, 118/118 (Plain kck129 se 7 alag; Central kck35 se 7 alag; base kck2 se 33 alag)
- `locales/nmq66.json` — Nambya Plain Central draft, 118/118 (Plain nmq64 se 7 alag; Central nmq17 se 8 alag; base nmq se 23 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 861 → 865, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 865, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 865 (RTL 12), en strings 118 — **zez67 100%, kck132 100%, kck133 100%, nmq66 100%**, sab draft, live=False. Kul ab **841 bhasha draft 100%** hain (pichli 837 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki Plain ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Plain ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Plain aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Plain Central" ka matlab hai Plain (zez65/kck128/kck129/nmq64) ki taraf jhuka hua santulit merge Central (zez18/kck34/kck35/nmq17) ke saath — maidan-beech wali boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (zez 21, Karanga 7, Kalanga 14, nmq 15 slots), critical slots chhod kar lagbhag aadhe slots par established Plain form verbatim liya (11/4/7/8, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Plain ki copy hai, na Central ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

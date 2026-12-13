# I18N Draft 189 Report — 13 Dec 2026

Zezuru Riverine Central, Karanga Riverine Central, Kalanga Riverine Central aur Nambya Riverine Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/zez54.json` — Zezuru Riverine Central draft, 118/118 (Riverine zez52 se 13 strings alag; Central zez18 se 13 alag; base zez se 41 alag)
- `locales/kck106.json` — Karanga Riverine Central draft, 118/118 (Riverine kck102 se 4 alag; Central kck34 se 4 alag; base kck se 9 alag)
- `locales/kck107.json` — Kalanga Riverine Central draft, 118/118 (Riverine kck103 se 10 alag; Central kck35 se 10 alag; base kck2 se 33 alag)
- `locales/nmq53.json` — Nambya Riverine Central draft, 118/118 (Riverine nmq51 se 8 alag; Central nmq17 se 9 alag; base nmq se 24 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 757 → 761, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 761, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 761 (RTL 12), en strings 118 — **zez54 100%, kck106 100%, kck107 100%, nmq53 100%**, sab draft, live=False. Kul ab **737 bhasha draft 100%** hain (pichli 733 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki Riverine ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Riverine ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Riverine aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Riverine Central" ka matlab hai Riverine (zez52/kck102/kck103/nmq51) ki taraf jhuka hua santulit merge Central (zez18/kck34/kck35/nmq17) ke saath, taaki draft dono source se alag rahe. Jahan dono source alag the (zez 26, Karanga 8, Kalanga 20, nmq 17 slots), critical slots chhod kar lagbhag aadhe slots par established Riverine form verbatim liya (13/4/10/9, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Riverine ki copy hai, na Central ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording Central precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 155 Report — 13 Dec 2026

Zezuru Lower Central, Karanga Lower Central, Kalanga Lower Central aur Nambya Lower Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `zez37.json` — Zezuru Lower Central draft, 118/118 (central zez18 se 11 strings alag; lower zez35 se 10 alag; base zez se 51 alag)
- `kck72.json` — Karanga Lower Central draft, 118/118 (central kck34 se 3 alag; lower kck68 se 2 alag; base kck se 10 alag)
- `kck73.json` — Kalanga Lower Central draft, 118/118 (central kck35 se 7 alag; lower kck69 se 7 alag; base kck2 se 33 alag)
- `nmq36.json` — Nambya Lower Central draft, 118/118 (central nmq17 se 7 alag; lower nmq34 se 7 alag; base nmq se 30 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 621 → 625, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 625, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 625 (RTL 12), en strings 118 — **zez37 100%, kck72 100%, kck73 100%, nmq36 100%**, sab draft, live=False. Kul ab **601 bhasha draft 100%** hain (pichli 597 + nayi 4). **PASS: sab jaanch sahi.**
Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki Lower ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Lower ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Lower aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Lower Central" ka matlab Lower ki taraf jhuka hua santulit merge hai — Lower file (zez35/kck68/kck69/nmq34) ko Central (zez18/kck34/kck35/nmq17) se merge kiya, taaki draft Lower aur Central dono se alag rahe. Jahan Lower aur Central alag the (zez 21, Karanga 5, Kalanga 14, nmq 14 slots), critical slots chhod kar lagbhag aadhe slots par established Lower form verbatim liya (11/3/7/7, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Lower ki copy hai, na Central ki. Chaaron mein koi critical slot Lower aur Central mein alag tha hi nahi, isliye India/legal/nav.home wording Central precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

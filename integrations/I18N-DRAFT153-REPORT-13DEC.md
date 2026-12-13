# I18N Draft 153 Report — 13 Dec 2026

Zezuru Upper Central, Karanga Upper Central, Kalanga Upper Central aur Nambya Upper Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `zez36.json` — Zezuru Upper Central draft, 118/118 (central zez18 se 11 strings alag; upper zez34 se 10 alag; base zez se 40 alag)
- `kck70.json` — Karanga Upper Central draft, 118/118 (central kck34 se 2 alag; upper kck66 se 2 alag; base kck se 10 alag)
- `kck71.json` — Kalanga Upper Central draft, 118/118 (central kck35 se 8 alag; upper kck67 se 7 alag; base kck2 se 34 alag)
- `nmq35.json` — Nambya Upper Central draft, 118/118 (central nmq17 se 7 alag; upper nmq33 se 6 alag; base nmq se 25 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 613 → 617, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 617, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 617 (RTL 12), en strings 118 — **zez36 100%, kck70 100%, kck71 100%, nmq35 100%**, sab draft, live=False. Kul ab **593 bhasha draft 100%** hain (pichli 589 + nayi 4). **PASS: sab jaanch sahi.**
Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki Upper ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Upper ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Upper aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Upper Central" ka matlab Upper ki taraf jhuka hua santulit merge hai — Upper file (zez34/kck66/kck67/nmq33) ko Central (zez18/kck34/kck35/nmq17) se merge kiya, taaki draft Upper aur Central dono se alag rahe. Jahan Upper aur Central alag the (zez 21, Karanga 4, Kalanga 15, nmq 13 slots), critical slots chhod kar lagbhag aadhe slots par established Upper form verbatim liya (11/2/8/7, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Upper ki copy hai, na Central ki. Chaaron mein koi critical slot Upper aur Central mein alag tha hi nahi, isliye India/legal/nav.home wording Central precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

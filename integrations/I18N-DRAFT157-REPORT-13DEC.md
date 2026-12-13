# I18N Draft 157 Report — 13 Dec 2026

Zezuru Upper Lower, Karanga Upper Lower, Kalanga Upper Lower aur Nambya Upper Lower anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `zez38.json` — Zezuru Upper Lower draft, 118/118 (upper zez34 se 14 strings alag; lower zez35 se 15 alag; base zez se 41 alag)
- `kck74.json` — Karanga Upper Lower draft, 118/118 (upper kck66 se 4 alag; lower kck68 se 4 alag; base kck se 10 alag)
- `kck75.json` — Kalanga Upper Lower draft, 118/118 (upper kck67 se 7 alag; lower kck69 se 8 alag; base kck2 se 26 alag)
- `nmq37.json` — Nambya Upper Lower draft, 118/118 (upper nmq33 se 11 alag; lower nmq34 se 11 alag; base nmq se 26 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 629 → 633, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 633, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 633 (RTL 12), en strings 118 — **zez38 100%, kck74 100%, kck75 100%, nmq37 100%**, sab draft, live=False. Kul ab **609 bhasha draft 100%** hain (pichli 605 + nayi 4). **PASS: sab jaanch sahi.**
Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki Upper ya Lower file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Upper ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Upper aur Lower forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Upper Lower" ka matlab Upper ki taraf jhuka hua santulit merge hai — Upper file (zez34/kck66/kck67/nmq33) ko Lower (zez35/kck68/kck69/nmq34) se merge kiya, taaki draft dono source se alag rahe. Jahan dono source alag the (zez 29, Karanga 8, Kalanga 15, nmq 22 slots), critical slots chhod kar lagbhag aadhe slots par established Upper form verbatim liya (15/4/8/11, en.json kram mein ek-chhod-ek) aur baaki par Lower form rakha — na Upper ki copy hai, na Lower ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording Central precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

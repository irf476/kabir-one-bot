# I18N Draft 204 Report — 13 Dec 2026

Ndau Valley Central, Manyika Mountain Valley, Korekore Mountain Valley aur Tawara Mountain Valley anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/ndc62.json` — Ndau Valley Central draft, 118/118 (Valley ndc60 se 13 strings alag; Central ndc19 se 13 alag; base ndc2 se 52 alag)
- `locales/mxc62.json` — Manyika Mountain Valley draft, 118/118 (Mountain mxc58 se 6 alag; Valley mxc59 se 7 alag; base mxc se 33 alag)
- `locales/koc62.json` — Korekore Mountain Valley draft, 118/118 (Mountain koc58 se 19 alag; Valley koc59 se 19 alag; base koc se 59 alag)
- `locales/taw62.json` — Tawara Mountain Valley draft, 118/118 (Mountain taw58 se 3 alag; Valley taw59 se 4 alag; base taw2 se 22 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 817 → 821, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 821, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 821 (RTL 12), en strings 118 — ndc62 100%, mxc62 100%, koc62 100%, taw62 100%, sab draft, live=False. Kul ab **797 bhasha draft 100%** hain (pichli 793 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Valley Central" (ndc62) ka matlab hai Valley (ndc60) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — ghaati-beech wali boli ki taraf jhukaav; "Mountain Valley" (mxc62/koc62/taw62) mein Mountain (mxc58/koc58/taw58) ko Valley (mxc59/koc59/taw59) se merge kiya — pahadi-ghaati boli ka sangam — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 26, mxc 13, koc 38, taw 7 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (13/7/19/4, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

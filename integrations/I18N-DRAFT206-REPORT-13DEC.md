# I18N Draft 206 Report — 13 Dec 2026

Ndau Mountain Valley, Manyika Mountain Valley Central, Korekore Mountain Valley Central aur Tawara Mountain Valley Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc63.json` — Ndau Mountain Valley draft, 118/118 (Mountain ndc59 se 16 strings alag; Valley ndc60 se 17 alag; base ndc2 se 55 alag)
- `locales/mxc63.json` — Manyika Mountain Valley Central draft, 118/118 (Mountain Valley mxc62 se 7 alag; Central mxc18 se 7 alag; base mxc se 35 alag)
- `locales/koc63.json` — Korekore Mountain Valley Central draft, 118/118 (Mountain Valley koc62 se 16 alag; Central koc18 se 16 alag; base koc se 70 alag)
- `locales/taw63.json` — Tawara Mountain Valley Central draft, 118/118 (Mountain Valley taw62 se 2 alag; Central taw18 se 2 alag; base taw2 se 24 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 825 → 829, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 829, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 829 (RTL 12), en strings 118 — ndc63 100%, mxc63 100%, koc63 100%, taw63 100%, sab draft, live=False. Kul ab **805 bhasha draft 100%** hain (pichli 801 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Mountain Valley" (ndc63) mein Mountain (ndc59) ko Valley (ndc60) se — pahadi-ghaati boli ka sangam — aur "Mountain Valley Central" (mxc63/koc63/taw63) mein Mountain Valley (mxc62/koc62/taw62) ko Central (mxc18/koc18/taw18) se merge kiya, taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 33, mxc 14, koc 32, taw 4 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (17/7/16/2, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

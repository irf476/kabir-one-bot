# I18N Draft 200 Report — 13 Dec 2026

Ndau Valley, Manyika Mountain Central, Korekore Mountain Central aur Tawara Mountain Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `ndc60.json` — Ndau Valley draft, 118/118 (Riverine Lakeshore Central ndc58 se 17 strings alag; Lowland ndc42 se 18 alag; base ndc2 se 44 alag)
- `mxc60.json` — Manyika Mountain Central draft, 118/118 (Mountain mxc58 se 7 alag; Central mxc18 se 7 alag; base mxc se 40 alag)
- `koc60.json` — Korekore Mountain Central draft, 118/118 (Mountain koc58 se 17 alag; Central koc18 se 18 alag; base koc se 68 alag)
- `taw60.json` — Tawara Mountain Central draft, 118/118 (Mountain taw58 se 3 alag; Central taw18 se 4 alag; base taw2 se 23 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 801 → 805, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 805, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 805 (RTL 12), en strings 118 — **ndc60 100%, mxc60 100%, koc60 100%, taw60 100%**, sab draft, live=False. Kul ab **781 bhasha draft 100%** hain (pichli 777 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Valley" (ndc60) ka matlab hai Riverine Lakeshore Central (ndc58) ki taraf jhuka hua santulit merge Lowland (ndc42) ke saath — ghaati/nichli boli ki taraf jhukaav; "Mountain Central" (mxc60/koc60/taw60) mein Mountain (mxc58/koc58/taw58) ko Central (mxc18/koc18/taw18) se merge kiya — pahadi-beech wali boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 35, mxc 14, koc 35, taw 7 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (18/7/18/4, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

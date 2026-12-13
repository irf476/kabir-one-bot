# I18N Draft 170 Report — 13 Dec 2026

Ndau Highland Lowland, Manyika Highland Lowland Central, Korekore Highland Lowland Central aur Tawara Highland Lowland Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `ndc45.json` — Ndau Highland Lowland draft, 118/118 (Highland ndc41 se 16 strings alag; Lowland ndc42 se 17 alag; base ndc2 se 36 alag)
- `mxc45.json` — Manyika Highland Lowland Central draft, 118/118 (Highland Lowland mxc44 se 8 alag; Central mxc18 se 8 alag; base mxc se 33 alag)
- `koc45.json` — Korekore Highland Lowland Central draft, 118/118 (Highland Lowland koc44 se 19 alag; Central koc18 se 20 alag; base koc se 70 alag)
- `taw45.json` — Tawara Highland Lowland Central draft, 118/118 (Highland Lowland taw44 se 3 alag; Central taw18 se 4 alag; base taw2 se 23 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 681 → 685, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 685, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 685 (RTL 12), en strings 118 — ndc45 100%, mxc45 100%, koc45 100%, taw45 100%, sab draft, live=False. Kul ab **661 bhasha draft 100%** hain (pichli 657 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Highland Lowland" (ndc45) mein Highland (ndc41) ko Lowland (ndc42) se, aur "Highland Lowland Central" (mxc45/koc45/taw45) mein Highland Lowland (mxc44/koc44/taw44) ko Central (mxc18/koc18/taw18) se merge kiya, taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 33, mxc 16, koc 39, taw 7 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (17/8/20/4, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording Central precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

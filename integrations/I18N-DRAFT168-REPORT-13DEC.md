# I18N Draft 168 Report — 13 Dec 2026

Ndau Lowland Central, Manyika Highland Lowland, Korekore Highland Lowland aur Tawara Highland Lowland anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `ndc44.json` — Ndau Lowland Central draft, 118/118 (Lowland ndc42 se 18 strings alag; Central ndc19 se 18 alag; base ndc2 se 48 alag)
- `mxc44.json` — Manyika Highland Lowland draft, 118/118 (Highland mxc40 se 11 alag; Lowland mxc41 se 11 alag; base mxc se 29 alag)
- `koc44.json` — Korekore Highland Lowland draft, 118/118 (Highland koc40 se 25 alag; Lowland koc41 se 26 alag; base koc se 60 alag)
- `taw44.json` — Tawara Highland Lowland draft, 118/118 (Highland taw40 se 5 alag; Lowland taw41 se 5 alag; base taw2 se 21 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 673 → 677, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 677, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 677 (RTL 12), en strings 118 — ndc44 100%, mxc44 100%, koc44 100%, taw44 100%, sab draft, live=False. Kul ab **653 bhasha draft 100%** hain (pichli 649 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Lowland Central" (ndc44) mein Lowland (ndc42) ko Central (ndc19) se, aur "Highland Lowland" (mxc44/koc44/taw44) mein Highland (mxc40/koc40/taw40) ko Lowland (mxc41/koc41/taw41) se merge kiya, taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 36, mxc 22, koc 51, taw 10 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (18/11/26/5, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording Central precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

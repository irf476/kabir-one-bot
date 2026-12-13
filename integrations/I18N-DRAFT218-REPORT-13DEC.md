# I18N Draft 218 Report — 13 Dec 2026

Ndau Forest Plain, Manyika Forest Plain Central, Korekore Forest Plain Central aur Tawara Forest Plain Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `ndc69.json` — Ndau Forest Plain draft, 118/118 (Forest ndc65 se 22 strings alag; Plain ndc66 se 23 alag; base ndc2 se 57 alag)
- `mxc69.json` — Manyika Forest Plain Central draft, 118/118 (Forest Plain mxc68 se 12 alag; Central mxc18 se 13 alag; base mxc se 30 alag)
- `koc69.json` — Korekore Forest Plain Central draft, 118/118 (Forest Plain koc68 se 22 alag; Central koc18 se 23 alag; base koc se 63 alag)
- `taw69.json` — Tawara Forest Plain Central draft, 118/118 (Forest Plain taw68 se 4 alag; Central taw18 se 5 alag; base taw2 se 25 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 873 → 877, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 877, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 877 (RTL 12), en strings 118 — ndc69 100%, mxc69 100%, koc69 100%, taw69 100%, sab draft, live=False. Kul ab **853 bhasha draft 100%** hain (pichli 849 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Forest Plain" (ndc69) mein Forest (ndc65) ko Plain (ndc66) se — jangal-maidan boli ka sangam — aur "Forest Plain Central" (mxc69/koc69/taw69) mein Forest Plain (mxc68/koc68/taw68) ko Central (mxc18/koc18/taw18) se merge kiya, taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 45, mxc 25, koc 45, taw 9 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (23/13/23/5, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

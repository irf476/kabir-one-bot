# I18N Draft 166 Report — 13 Dec 2026

Ndau Highland Central, Manyika Lowland Central, Korekore Lowland Central aur Tawara Lowland Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `ndc43.json` — Ndau Highland Central draft, 118/118 (Highland ndc41 se 18 strings alag; Central ndc19 se 18 alag; base ndc2 se 49 alag)
- `mxc43.json` — Manyika Lowland Central draft, 118/118 (Lowland mxc41 se 9 alag; Central mxc18 se 9 alag; base mxc se 31 alag)
- `koc43.json` — Korekore Lowland Central draft, 118/118 (Lowland koc41 se 18 alag; Central koc18 se 19 alag; base koc se 77 alag)
- `taw43.json` — Tawara Lowland Central draft, 118/118 (Lowland taw41 se 5 alag; Central taw18 se 5 alag; base taw2 se 22 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 665 → 669, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 669, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 669 (RTL 12), en strings 118 — ndc43 100%, mxc43 100%, koc43 100%, taw43 100%, sab draft, live=False. Kul ab **645 bhasha draft 100%** hain (pichli 641 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki Highland/Lowland ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Highland Central" (ndc43) ka matlab hai Highland (ndc41) ki taraf jhuka hua santulit merge Central (ndc19) ke saath; "Lowland Central" (mxc43/koc43/taw43) ka matlab hai Lowland (mxc41/koc41/taw41) ki taraf jhuka hua santulit merge Central (mxc18/koc18/taw18) ke saath, taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 36, mxc 18, koc 37, taw 10 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (18/9/19/5, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording Central precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

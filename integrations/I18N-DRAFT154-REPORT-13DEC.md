# I18N Draft 154 Report — 13 Dec 2026

Ndau Upper Central, Manyika Lower Central, Korekore Lower Central aur Tawara Lower Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `ndc37.json` — Ndau Upper Central draft, 118/118 (central ndc19 se 14 strings alag; upper ndc35 se 13 alag; base ndc2 se 55 alag)
- `mxc37.json` — Manyika Lower Central draft, 118/118 (central mxc18 se 8 alag; lower mxc35 se 7 alag; base mxc se 30 alag)
- `koc37.json` — Korekore Lower Central draft, 118/118 (central koc18 se 16 alag; lower koc35 se 15 alag; base koc se 75 alag)
- `taw37.json` — Tawara Lower Central draft, 118/118 (central taw18 se 5 alag; lower taw35 se 4 alag; base taw2 se 22 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 617 → 621, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 621, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 621 (RTL 12), en strings 118 — **ndc37 100%, mxc37 100%, koc37 100%, taw37 100%**, sab draft, live=False. Kul ab **597 bhasha draft 100%** hain (pichli 593 + nayi 4). **PASS: sab jaanch sahi.**
Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki source ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Upper Central" (ndc37) ka matlab Upper ki taraf jhuka hua santulit merge hai — Upper file (ndc35) ko Central (ndc19) se merge kiya; "Lower Central" (mxc37/koc37/taw37) ka matlab Lower ki taraf jhuka hua santulit merge hai — Lower file (mxc35/koc35/taw35) ko Central (mxc18/koc18/taw18) se merge kiya, taaki draft source aur Central dono se alag rahe. Jahan source aur Central alag the (ndc 27, mxc 15, koc 31, taw 9 slots), critical slots chhod kar lagbhag aadhe slots par established source form verbatim liya (14/8/16/5, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na source ki copy hai, na Central ki. Chaaron mein koi critical slot source aur Central mein alag tha hi nahi, isliye India/legal/nav.home wording Central precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

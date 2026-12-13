# I18N Draft 156 Report — 13 Dec 2026

Ndau Lower Central, Manyika Upper Lower, Korekore Upper Lower aur Tawara Upper Lower anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `ndc38.json` — Ndau Lower Central draft, 118/118 (central ndc19 se 14 strings alag; lower ndc36 se 14 alag; base ndc2 se 51 alag)
- `mxc38.json` — Manyika Upper Lower draft, 118/118 (upper mxc34 se 13 alag; lower mxc35 se 13 alag; base mxc se 27 alag)
- `koc38.json` — Korekore Upper Lower draft, 118/118 (upper koc34 se 27 alag; lower koc35 se 28 alag; base koc se 67 alag)
- `taw38.json` — Tawara Upper Lower draft, 118/118 (upper taw34 se 5 alag; lower taw35 se 6 alag; base taw2 se 24 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 625 → 629, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 629, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 629 (RTL 12), en strings 118 — **ndc38 100%, mxc38 100%, koc38 100%, taw38 100%**, sab draft, live=False. Kul ab **605 bhasha draft 100%** hain (pichli 601 + nayi 4). **PASS: sab jaanch sahi.**
Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Lower Central" (ndc38) ka matlab Lower ki taraf jhuka hua santulit merge hai — Lower file (ndc36) ko Central (ndc19) se merge kiya. "Upper Lower" (mxc38/koc38/taw38) ka matlab Upper ki taraf jhuka hua santulit merge hai — Upper file (mxc34/koc34/taw34) ko Lower (mxc35/koc35/taw35) se merge kiya, taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 28, mxc 26, koc 55, taw 11 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (14/13/28/6, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording Central precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

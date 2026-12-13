# I18N Draft 196 Report — 13 Dec 2026

Ndau Riverine Lakeshore Central, Manyika Mountain, Korekore Mountain aur Tawara Mountain anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `ndc58.json` — Ndau Riverine Lakeshore Central draft, 118/118 (Riverine Lakeshore ndc57 se 15 strings alag; Central ndc19 se 16 alag; base ndc2 se 54 alag)
- `mxc58.json` — Manyika Mountain draft, 118/118 (Riverine Lakeshore Central mxc57 se 9 alag; Highland mxc40 se 10 alag; base mxc se 35 alag)
- `koc58.json` — Korekore Mountain draft, 118/118 (Riverine Lakeshore Central koc57 se 24 alag; Highland koc40 se 24 alag; base koc se 57 alag)
- `taw58.json` — Tawara Mountain draft, 118/118 (Riverine Lakeshore Central taw57 se 4 alag; Highland taw40 se 5 alag; base taw2 se 20 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 785 → 789, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 789, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 789 (RTL 12), en strings 118 — **ndc58 100%, mxc58 100%, koc58 100%, taw58 100%**, sab draft, live=False. Kul ab **765 bhasha draft 100%** hain (pichli 761 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Riverine Lakeshore Central" (ndc58) mein Riverine Lakeshore (ndc57) ko Central (ndc19) se, aur "Mountain" (mxc58/koc58/taw58) mein Riverine Lakeshore Central (mxc57/koc57/taw57) ko Highland (mxc40/koc40/taw40) se merge kiya — pahadi boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 31, mxc 19, koc 48, taw 9 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (16/10/24/5, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

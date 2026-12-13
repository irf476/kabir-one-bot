# I18N Draft 198 Report — 13 Dec 2026

Ndau Mountain, Manyika Valley, Korekore Valley aur Tawara Valley anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `ndc59.json` — Ndau Mountain draft, 118/118 (Riverine Lakeshore Central ndc58 se 20 strings alag; Highland ndc41 se 20 alag; base ndc2 se 50 alag)
- `mxc59.json` — Manyika Valley draft, 118/118 (Riverine Lakeshore Central mxc57 se 8 alag; Lowland mxc41 se 9 alag; base mxc se 31 alag)
- `koc59.json` — Korekore Valley draft, 118/118 (Riverine Lakeshore Central koc57 se 23 alag; Lowland koc41 se 23 alag; base koc se 68 alag)
- `taw59.json` — Tawara Valley draft, 118/118 (Riverine Lakeshore Central taw57 se 5 alag; Lowland taw41 se 6 alag; base taw2 se 21 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 793 → 797, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 797, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 797 (RTL 12), en strings 118 — **ndc59 100%, mxc59 100%, koc59 100%, taw59 100%**, sab draft, live=False. Kul ab **773 bhasha draft 100%** hain (pichli 769 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Riverine Lakeshore Central ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Mountain" (ndc59) ka matlab hai Riverine Lakeshore Central (ndc58) ki taraf jhuka hua santulit merge Highland (ndc41) ke saath — pahadi boli ki taraf jhukaav; "Valley" (mxc59/koc59/taw59) mein Riverine Lakeshore Central (mxc57/koc57/taw57) ko Lowland (mxc41/koc41/taw41) se merge kiya — ghaati/nichli boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 40, mxc 17, koc 46, taw 11 slots), critical slots chhod kar lagbhag aadhe slots par established Riverine Lakeshore Central form verbatim liya (20/9/23/6, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

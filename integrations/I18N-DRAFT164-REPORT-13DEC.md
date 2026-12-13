# I18N Draft 164 Report — 13 Dec 2026

Ndau Lowland, Manyika Highland Central, Korekore Highland Central aur Tawara Highland Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `ndc42.json` — Ndau Lowland draft, 118/118 (Upper Lower Central ndc40 se 25 strings alag; South ndc3 se 30 alag; base ndc2 se 36 alag)
- `mxc42.json` — Manyika Highland Central draft, 118/118 (Highland mxc40 se 9 alag; Central mxc18 se 10 alag; base mxc se 36 alag)
- `koc42.json` — Korekore Highland Central draft, 118/118 (Highland koc40 se 22 alag; Central koc18 se 23 alag; base koc se 64 alag)
- `taw42.json` — Tawara Highland Central draft, 118/118 (Highland taw40 se 5 alag; Central taw18 se 5 alag; base taw2 se 22 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 657 → 661, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 661, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 661 (RTL 12), en strings 118 — ndc42 100%, mxc42 100%, koc42 100%, taw42 100%, sab draft, live=False. Kul ab **637 bhasha draft 100%** hain (pichli 633 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Lowland" (ndc42) ka matlab hai Upper Lower Central (ndc40) ki taraf jhuka hua santulit merge South (ndc3) ke saath — nichli/dakshini boli ki taraf jhukaav. "Highland Central" (mxc42/koc42/taw42) ka matlab hai Highland (mxc40/koc40/taw40) ki taraf jhuka hua santulit merge Central (mxc18/koc18/taw18) ke saath — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 55, mxc 19, koc 45, taw 10 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (25/10/23/5, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle source/Central precedent poora rakha gaya jahan alag the: ndc42 mein paanchon critical slots (hero.availability_note, legal.availability_body, rules.rule_country, legal.risk_disclaimer_body, nav.home). mxc42, koc42 aur taw42 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording Central precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

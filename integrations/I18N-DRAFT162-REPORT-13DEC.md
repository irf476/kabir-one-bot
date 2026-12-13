# I18N Draft 162 Report — 13 Dec 2026

Ndau Highland, Manyika Lowland, Korekore Lowland aur Tawara Lowland anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `ndc41.json` — Ndau Highland draft, 118/118 (Upper Lower Central ndc40 se 20 strings alag; North ndc4 se 26 alag; base ndc2 se 41 alag)
- `mxc41.json` — Manyika Lowland draft, 118/118 (Upper Lower Central mxc39 se 14 alag; South mxc2 se 18 alag; base mxc se 24 alag)
- `koc41.json` — Korekore Lowland draft, 118/118 (Upper Lower Central koc39 se 28 alag; South koc2 se 32 alag; base koc se 68 alag)
- `taw41.json` — Tawara Lowland draft, 118/118 (Upper Lower Central taw39 se 8 alag; South taw4 se 12 alag; base taw2 se 19 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 649 → 653, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 653, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 653 (RTL 12), en strings 118 — ndc41 100%, mxc41 100%, koc41 100%, taw41 100%, sab draft, live=False. Kul ab **629 bhasha draft 100%** hain (pichli 625 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Highland" (ndc41) ka matlab hai Upper Lower Central (ndc40) ki taraf jhuka hua santulit merge North (ndc4) ke saath — oonchi/uttari boli ki taraf jhukaav. "Lowland" (mxc41/koc41/taw41) ka matlab hai Upper Lower Central (mxc39/koc39/taw39) ki taraf jhuka hua santulit merge South (mxc2/koc2/taw4) ke saath — nichli/dakshini boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 46, mxc 32, koc 60, taw 20 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (21/15/28/9, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle source/Central precedent poora rakha gaya jahan alag the: ndc41 mein paanchon critical slots; mxc41 aur taw41 mein hero.availability_note, legal.availability_body aur rules.rule_country; koc41 mein hero.availability_note, legal.availability_body, rules.rule_country aur legal.risk_disclaimer_body. Baaki critical slots dono source mein alag the hi nahi, isliye India/legal/nav.home wording Central precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

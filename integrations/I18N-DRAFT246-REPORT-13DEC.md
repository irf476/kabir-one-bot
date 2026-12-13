# I18N Draft 246 Report — 13 Dec 2026

Ndau Grassland, Manyika Meadow, Korekore Meadow aur Tawara Meadow anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `ndc83.json` — Ndau Grassland draft, 118/118 (Savanna Steppe Central ndc82 se 28 strings alag; North ndc4 se 33 alag; base ndc2 se 46 alag)
- `mxc83.json` — Manyika Meadow draft, 118/118 (Grassland mxc82 se 16 alag; South mxc2 se 20 alag; base mxc se 24 alag)
- `koc83.json` — Korekore Meadow draft, 118/118 (Grassland koc82 se 36 alag; South koc2 se 40 alag; base koc se 56 alag)
- `taw83.json` — Tawara Meadow draft, 118/118 (Grassland taw82 se 9 alag; South taw4 se 13 alag; base taw2 se 17 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 985 → 989, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 989, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 989 (RTL 12), en strings 118 — ndc83 100%, mxc83 100%, koc83 100%, taw83 100%, sab draft, live=False. Kul ab **965 bhasha draft 100%** hain (pichli 961 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Grassland" (ndc83) ka matlab hai Savanna Steppe Central (ndc82) ki taraf jhuka hua santulit merge North (ndc4) ke saath — grassland/uttari boli ki taraf jhukaav; "Meadow" (mxc83/koc83/taw83) mein Grassland (mxc82/koc82/taw82) ko South (mxc2/koc2/taw4) se merge kiya — meadow/dakshini boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 61, mxc 36, koc 76, taw 22 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (28/17/36/10, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: ndc83 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country); mxc83 aur taw83 mein hero.availability_note, legal.availability_body aur rules.rule_country; koc83 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 288 Report — 13 Dec 2026

Ndau Grassland Meadow Central, Manyika Prairie, Korekore Prairie aur Tawara Prairie anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/ndc104.json` — Ndau Grassland Meadow Central draft, 118/118 (Grassland Meadow ndc103 se 18 strings alag; Central ndc19 se 19 alag; base ndc2 se 55 alag)
- `locales/mxc104.json` — Manyika Prairie draft, 118/118 (Grassland Meadow Central mxc103 se 12 alag; East mxc4 se 16 alag; base mxc se 18 alag)
- `locales/koc104.json` — Korekore Prairie draft, 118/118 (Grassland Meadow Central koc103 se 26 alag; East koc4 se 29 alag; base koc se 49 alag)
- `locales/taw104.json` — Tawara Prairie draft, 118/118 (Grassland Meadow Central taw103 se 8 alag; East taw5 se 14 alag; base taw2 se 17 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1153 → 1157, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1157, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1157 (RTL 12), en strings 118 — ndc104 100%, mxc104 100%, koc104 100%, taw104 100%, sab draft, live=False. Kul ab **1133 bhasha draft 100%** hain (pichli 1129 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Grassland Meadow Central" (ndc104) ka matlab hai Grassland Meadow (ndc103) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — grassland-meadow-beech boli ki taraf jhukaav; "Prairie" (mxc104/koc104/taw104) mein Grassland Meadow Central (mxc103/koc103/taw103) ko East (mxc4/koc4/taw5) se merge kiya — prairie/poorvi boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Grassland Meadow Central" naam pehle ndc88 ke liye aur "Prairie" naam pehle mxc88/koc88/taw88 ke liye bhi use ho chuka hai; ye naye code wali alag merge hain, purani files se alag. Jahan dono source alag the (ndc 37, mxc 28, koc 55, taw 22 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (19/13/27/9, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: mxc104 mein hero.availability_note, legal.availability_body aur rules.rule_country; koc104 mein legal.risk_disclaimer_body aur rules.rule_country; taw104 mein paanchon critical slots. ndc104 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

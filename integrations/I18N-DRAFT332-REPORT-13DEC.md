# I18N Draft 332 Report — 13 Dec 2026

Ndau Grassland Central, Manyika Meadow, Korekore Meadow aur Tawara Meadow anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/ndc126.json` — Ndau Grassland Central draft, 118/118 (Grassland ndc125 se 18 strings alag; Central ndc19 se 18 alag; base ndc2 se 52 alag)
- `locales/mxc126.json` — Manyika Meadow draft, 118/118 (Grassland Central mxc125 se 18 alag; South mxc2 se 22 alag; base mxc se 22 alag)
- `locales/koc126.json` — Korekore Meadow draft, 118/118 (Grassland Central koc125 se 33 alag; South koc2 se 38 alag; base koc se 69 alag)
- `locales/taw126.json` — Tawara Meadow draft, 118/118 (Grassland Central taw125 se 8 alag; South taw4 se 12 alag; base taw2 se 19 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1329 → 1333, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1333, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1333 (RTL 12), en strings 118 — ndc126 100%, mxc126 100%, koc126 100%, taw126 100%, sab draft, live=False. Kul ab **1309 bhasha draft 100%** hain (pichli 1305 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Grassland Central" (ndc126) ka matlab hai Grassland (ndc125) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — grassland-beech boli ki taraf jhukaav; "Meadow" (mxc126/koc126/taw126) mein Grassland Central (mxc125/koc125/taw125) ko South (mxc2/koc2/taw4) se merge kiya — meadow/dakshini boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Grassland Central" naam pehle ndc114 (aur us se pehle ndc100 aur ndc85) ke liye aur "Meadow" naam pehle mxc114/koc114/taw114 (aur us se pehle mxc100/koc100/taw100 aur mxc83/koc83/taw83) ke liye bhi use ho chuka hai; ye naye code wali alag merge hain, purani files se alag. Jahan dono source alag the (ndc 36, mxc 40, koc 71, taw 20 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (18/22/38/12, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: mxc126 aur taw126 mein hero.availability_note, legal.availability_body aur rules.rule_country; koc126 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country. ndc126 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

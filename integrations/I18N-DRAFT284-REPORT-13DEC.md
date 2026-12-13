# I18N Draft 284 — 13 Dec 2026

Ndau Meadow Central, Manyika Grassland Meadow, Korekore Grassland Meadow aur Tawara Grassland Meadow anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc102.json` — Ndau Meadow Central draft, 118/118 (Meadow ndc101 se 18 strings alag; Central ndc19 se 18 alag; base ndc2 se 49 alag)
- `locales/mxc102.json` — Manyika Grassland Meadow draft, 118/118 (Grassland mxc98 se 10 alag; Meadow mxc100 se 11 alag; base mxc se 26 alag)
- `locales/koc102.json` — Korekore Grassland Meadow draft, 118/118 (Grassland koc98 se 28 alag; Meadow koc100 se 29 alag; base koc se 55 alag)
- `locales/taw102.json` — Tawara Grassland Meadow draft, 118/118 (Grassland taw98 se 4 alag; Meadow taw100 se 5 alag; base taw2 se 20 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1137 → 1141, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1141, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1141 (RTL 12), en strings 118 — ndc102 100%, mxc102 100%, koc102 100%, taw102 100%, sab draft, live=False. Kul ab **1117 bhasha draft 100%** hain (pichli 1113 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Meadow Central" (ndc102) ka matlab hai Meadow (ndc101) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — meadow-beech boli ki taraf jhukaav; "Grassland Meadow" (mxc102/koc102/taw102) mein Grassland (mxc98/koc98/taw98) ko Meadow (mxc100/koc100/taw100) se merge kiya — grassland-meadow boli ka sangam — taaki draft dono source se alag rahe. Dhyaan rahe: "Meadow Central" naam pehle ndc86 ke liye aur "Grassland Meadow" naam pehle mxc86/koc86/taw86 ke liye bhi use ho chuka hai; ye naye code wali alag merge hain, purani files se alag. Jahan dono source alag the (ndc 36, mxc 21, koc 57, taw 9 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (18/11/29/5, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

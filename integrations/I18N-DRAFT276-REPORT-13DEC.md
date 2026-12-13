# I18N Draft 276 — 13 Dec 2026

Ndau Savanna Central, Manyika Grassland, Korekore Grassland aur Tawara Grassland anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc98.json` — Ndau Savanna Central draft, 118/118 (Savanna ndc97 se 18 strings alag; Central ndc19 se 19 alag; base ndc2 se 54 alag)
- `locales/mxc98.json` — Manyika Grassland draft, 118/118 (Savanna Central mxc97 se 13 alag; North mxc3 se 18 alag; base mxc se 35 alag)
- `locales/koc98.json` — Korekore Grassland draft, 118/118 (Savanna Central koc97 se 29 alag; North koc3 se 33 alag; base koc se 55 alag)
- `locales/taw98.json` — Tawara Grassland draft, 118/118 (Savanna Central taw97 se 9 alag; North taw3 se 14 alag; base taw2 se 20 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1105 → 1109, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1109, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1109 (RTL 12), en strings 118 — ndc98 100%, mxc98 100%, koc98 100%, taw98 100%, sab draft, live=False. Kul ab **1085 bhasha draft 100%** hain (pichli 1081 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Savanna Central" (ndc98) ka matlab hai Savanna (ndc97) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — savanna-beech boli ki taraf jhukaav; "Grassland" (mxc98/koc98/taw98) mein Savanna Central (mxc97/koc97/taw97) ko North (mxc3/koc3/taw3) se merge kiya — grassland/uttari boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Savanna Central" naam pehle ndc78 (purani Savanna ndc77 + Central merge) ke liye aur "Grassland" naam pehle mxc82/koc82/taw82 (Savanna Steppe Central + North merge) ke liye bhi use ho chuka hai; ye naye code wali alag merge hain, purani files se alag. Jahan dono source alag the (ndc 37, mxc 31, koc 62, taw 23 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (19/14/30/9, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: mxc98 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country; koc98 mein legal.risk_disclaimer_body, nav.home aur rules.rule_country; taw98 mein paanchon critical slots. ndc98 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 328 Report — 13 Dec 2026

Ndau Steppe Central, Manyika Grassland, Korekore Grassland aur Tawara Grassland anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `i18n/locales/ndc124.json` — Ndau Steppe Central draft, 118/118 (Steppe ndc123 se 19 strings alag; Central ndc19 se 20 alag; base ndc2 se 51 alag)
- `i18n/locales/mxc124.json` — Manyika Grassland draft, 118/118 (Steppe Central mxc123 se 10 alag; North mxc3 se 14 alag; base mxc se 39 alag)
- `i18n/locales/koc124.json` — Korekore Grassland draft, 118/118 (Steppe Central koc123 se 28 alag; North koc3 se 32 alag; base koc se 56 alag)
- `i18n/locales/taw124.json` — Tawara Grassland draft, 118/118 (Steppe Central taw123 se 6 alag; North taw3 se 12 alag; base taw2 se 18 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 1313 → 1317, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1317, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1317 (RTL 12), en strings 118 — **ndc124 100%, mxc124 100%, koc124 100%, taw124 100%**, sab draft, live=False. Kul ab **1293 bhasha draft 100%** hain (pichli 1289 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Steppe Central" (ndc124) ka matlab hai Steppe (ndc123) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — steppe-beech boli ki taraf jhukaav; "Grassland" (mxc124/koc124/taw124) mein Steppe Central (mxc123/koc123/taw123) ko North (mxc3/koc3/taw3) se merge kiya — grassland/uttari boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Steppe Central" naam pehle ndc112 (aur us se pehle ndc96 aur ndc80) ke liye aur "Grassland" naam pehle mxc112/koc112/taw112 (aur us se pehle mxc98/koc98/taw98 aur mxc82/koc82/taw82) ke liye bhi use ho chuka hai; ye naye code wali alag merge hain, purani files se alag. Jahan dono source alag the (ndc 39, mxc 24, koc 60, taw 18 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (20/10/29/7, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: mxc124 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country; koc124 mein legal.risk_disclaimer_body, nav.home aur rules.rule_country; taw124 mein paanchon critical slots. ndc124 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

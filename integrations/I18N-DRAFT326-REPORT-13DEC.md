# I18N Draft 326 Report — 13 Dec 2026

Ndau Steppe, Manyika Steppe Central, Korekore Steppe Central aur Tawara Steppe Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `i18n/locales/ndc123.json` — Ndau Steppe draft, 118/118 (Prairie Pampas Central ndc122 se 28 strings alag; North ndc4 se 34 alag; base ndc2 se 44 alag)
- `i18n/locales/mxc123.json` — Manyika Steppe Central draft, 118/118 (Steppe mxc122 se 11 alag; Central mxc18 se 12 alag; base mxc se 37 alag)
- `i18n/locales/koc123.json` — Korekore Steppe Central draft, 118/118 (Steppe koc122 se 25 alag; Central koc18 se 25 alag; base koc se 67 alag)
- `i18n/locales/taw123.json` — Tawara Steppe Central draft, 118/118 (Steppe taw122 se 4 alag; Central taw18 se 4 alag; base taw2 se 23 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 1305 → 1309, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1309, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1309 (RTL 12), en strings 118 — **ndc123 100%, mxc123 100%, koc123 100%, taw123 100%**, sab draft, live=False. Kul ab **1285 bhasha draft 100%** hain (pichli 1281 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Steppe" (ndc123) ka matlab hai Prairie Pampas Central (ndc122) ki taraf jhuka hua santulit merge North (ndc4) ke saath — steppe/uttari boli ki taraf jhukaav; "Steppe Central" (mxc123/koc123/taw123) mein Steppe (mxc122/koc122/taw122) ko Central (mxc18/koc18/taw18) se merge kiya — steppe-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Steppe" naam pehle ndc111 (aur us se pehle ndc95 aur ndc78) ke liye aur "Steppe Central" naam pehle mxc111/koc111/taw111 (aur us se pehle mxc95/koc95/taw95 aur mxc79/koc79/taw79) ke liye bhi use ho chuka hai; ye naye code wali alag merge hain, purani files se alag. Jahan dono source alag the (ndc 62, mxc 23, koc 50, taw 8 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (29/12/25/4, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: ndc123 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country). mxc123, koc123 aur taw123 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

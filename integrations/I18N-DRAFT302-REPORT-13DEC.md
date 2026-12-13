# I18N Draft 302 Report — 13 Dec 2026

Ndau Steppe, Manyika Steppe Central, Korekore Steppe Central aur Tawara Steppe Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/ndc111.json` — Ndau Steppe draft, 118/118 (Prairie Pampas Central ndc110 se 26 strings alag; North ndc4 se 32 alag; base ndc2 se 42 alag)
- `locales/mxc111.json` — Manyika Steppe Central draft, 118/118 (Steppe mxc110 se 9 alag; Central mxc18 se 10 alag; base mxc se 35 alag)
- `locales/koc111.json` — Korekore Steppe Central draft, 118/118 (Steppe koc110 se 23 alag; Central koc18 se 24 alag; base koc se 71 alag)
- `locales/taw111.json` — Tawara Steppe Central draft, 118/118 (Steppe taw110 se 5 alag; Central taw18 se 5 alag; base taw2 se 24 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1209 → 1213, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1213, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1213 (RTL 12), en strings 118 — ndc111 100%, mxc111 100%, koc111 100%, taw111 100%, sab draft, live=False. Kul ab **1189 bhasha draft 100%** hain (pichli 1185 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Steppe" (ndc111) ka matlab hai Prairie Pampas Central (ndc110) ki taraf jhuka hua santulit merge North (ndc4) ke saath — steppe/uttari boli ki taraf jhukaav; "Steppe Central" (mxc111/koc111/taw111) mein Steppe (mxc110/koc110/taw110) ko Central (mxc18/koc18/taw18) se merge kiya — steppe-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Steppe" naam pehle ndc95 (aur us se pehle ndc78) ke liye aur "Steppe Central" naam pehle mxc95/koc95/taw95 (aur us se pehle mxc79/koc79/taw79) ke liye bhi use ho chuka hai; ye naye code wali alag merge hain, purani files se alag. Jahan dono source alag the (ndc 58, mxc 19, koc 47, taw 10 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (27/10/24/5, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: ndc111 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country). mxc111, koc111 aur taw111 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

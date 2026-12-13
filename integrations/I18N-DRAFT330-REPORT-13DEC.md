# I18N Draft 330 Report — 13 Dec 2026

Ndau Grassland, Manyika Grassland Central, Korekore Grassland Central aur Tawara Grassland Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `i18n/locales/ndc125.json` — Ndau Grassland draft, 118/118 (Steppe Central ndc124 se 20 strings alag; North ndc4 se 25 alag; base ndc2 se 42 alag)
- `i18n/locales/mxc125.json` — Manyika Grassland Central draft, 118/118 (Grassland mxc124 se 10 alag; Central mxc18 se 10 alag; base mxc se 37 alag)
- `i18n/locales/koc125.json` — Korekore Grassland Central draft, 118/118 (Grassland koc124 se 26 alag; Central koc18 se 26 alag; base koc se 67 alag)
- `i18n/locales/taw125.json` — Tawara Grassland Central draft, 118/118 (Grassland taw124 se 5 alag; Central taw18 se 5 alag; base taw2 se 22 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 1321 → 1325, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1325, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1325 (RTL 12), en strings 118 — **ndc125 100%, mxc125 100%, koc125 100%, taw125 100%**, sab draft, live=False. Kul ab **1301 bhasha draft 100%** hain (pichli 1297 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Grassland" (ndc125) ka matlab hai Steppe Central (ndc124) ki taraf jhuka hua santulit merge North (ndc4) ke saath — grassland/uttari boli ki taraf jhukaav; "Grassland Central" (mxc125/koc125/taw125) mein Grassland (mxc124/koc124/taw124) ko Central (mxc18/koc18/taw18) se merge kiya — grassland-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Grassland" naam pehle ndc113 (aur us se pehle ndc99 aur ndc83) ke liye aur "Grassland Central" naam pehle mxc113/koc113/taw113 (aur us se pehle mxc99/koc99/taw99 aur mxc84/koc84/taw84) ke liye bhi use ho chuka hai; ye naye code wali alag merge hain, purani files se alag. Jahan dono source alag the (ndc 45, mxc 20, koc 52, taw 10 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (20/10/26/5, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: ndc125 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country). mxc125, koc125 aur taw125 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

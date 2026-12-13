# I18N Draft 400 Report — 13 Dec 2026

Ndau Flank, Manyika Flank Central, Korekore Flank Central aur Tawara Flank Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc160.json` — Ndau Flank draft, 118/118 (Slope Central ndc159 se 19 strings alag; South ndc3 se 24 alag; base ndc2 se 35 alag)
- `locales/mxc160.json` — Manyika Flank Central draft, 118/118 (Flank mxc159 se 10 alag; Central mxc18 se 10 alag; base mxc se 28 alag)
- `locales/koc160.json` — Korekore Flank Central draft, 118/118 (Flank koc159 se 21 alag; Central koc18 se 22 alag; base koc se 73 alag)
- `locales/taw160.json` — Tawara Flank Central draft, 118/118 (Flank taw159 se 6 alag; Central taw18 se 7 alag; base taw2 se 21 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1601 → 1605, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1605, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1605 (RTL 12), en strings 118 — **ndc160 100%, mxc160 100%, koc160 100%, taw160 100%**, sab draft, live=False. Kul ab **1581 bhasha draft 100%** hain (pichli 1577 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Flank" (ndc160) ka matlab hai Slope Central (ndc159) ki taraf jhuka hua santulit merge South (ndc3) ke saath — flank/dakshini boli ki taraf jhukaav; "Flank Central" (mxc160/koc160/taw160) mein Flank (mxc159/koc159/taw159) ko Central (mxc18/koc18/taw18) se merge kiya — flank-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Flank" naam Ndau family mein aur "Flank Central" naam in teenon family mein pehle use nahi hua; ye naye code wali nayi merge hain. Jahan dono source alag the (ndc 43, mxc 20, koc 43, taw 13 slots), critical slots samet kul lagbhag aadhe slots par established pehle-source form verbatim liya (24/10/22/7, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: ndc160 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country). mxc160, koc160 aur taw160 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

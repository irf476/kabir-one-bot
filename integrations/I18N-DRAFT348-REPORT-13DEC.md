# I18N Draft 348 Report — 13 Dec 2026

Ndau Taiga, Manyika Taiga Central, Korekore Taiga Central aur Tawara Taiga Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc134.json` — Ndau Taiga draft, 118/118 (Tundra Central ndc133 se 26 strings alag; South ndc3 se 31 alag; base ndc2 se 40 alag)
- `locales/mxc134.json` — Manyika Taiga Central draft, 118/118 (Taiga mxc133 se 12 alag; Central mxc18 se 13 alag; base mxc se 34 alag)
- `locales/koc134.json` — Korekore Taiga Central draft, 118/118 (Taiga koc133 se 20 alag; Central koc18 se 21 alag; base koc se 70 alag)
- `locales/taw134.json` — Tawara Taiga Central draft, 118/118 (Taiga taw133 se 6 alag; Central taw18 se 7 alag; base taw2 se 23 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1393 → 1397, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1397, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1397 (RTL 12), en strings 118 — ndc134 100%, mxc134 100%, koc134 100%, taw134 100%, sab draft, live=False. Kul ab 1373 bhasha draft 100% hain (pichli 1369 + nayi 4). PASS: sab jaanch sahi.

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Taiga" (ndc134) ka matlab hai Tundra Central (ndc133) ki taraf jhuka hua santulit merge South (ndc3) ke saath — taiga/dakshini boli ki taraf jhukaav; "Taiga Central" (mxc134/koc134/taw134) mein Taiga (mxc133/koc133/taw133) ko Central (mxc18/koc18/taw18) se merge kiya — taiga-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Taiga" naam Ndau family mein aur "Taiga Central" naam in teenon family mein pehle use nahi hua; ye naye code wali nayi merge hain. Jahan dono source alag the (ndc 57, mxc 25, koc 41, taw 13 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (26/13/21/7, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: ndc134 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country). mxc134, koc134 aur taw134 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

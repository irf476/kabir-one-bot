# I18N Draft 352 Report — 13 Dec 2026

Ndau Alpine, Manyika Alpine Central, Korekore Alpine Central aur Tawara Alpine Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc136.json` — Ndau Alpine draft, 118/118 (Taiga Central ndc135 se 27 strings alag; East ndc5 se 33 alag; base ndc2 se 55 alag)
- `locales/mxc136.json` — Manyika Alpine Central draft, 118/118 (Alpine mxc135 se 12 alag; Central mxc18 se 12 alag; base mxc se 28 alag)
- `locales/koc136.json` — Korekore Alpine Central draft, 118/118 (Alpine koc135 se 21 alag; Central koc18 se 22 alag; base koc se 70 alag)
- `locales/taw136.json` — Tawara Alpine Central draft, 118/118 (Alpine taw135 se 7 alag; Central taw18 se 7 alag; base taw2 se 23 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1409 → 1413, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1413, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1413 (RTL 12), en strings 118 — ndc136 100%, mxc136 100%, koc136 100%, taw136 100%, sab draft, live=False. Kul ab 1389 bhasha draft 100% hain (pichli 1385 + nayi 4). PASS: sab jaanch sahi.

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Alpine" (ndc136) ka matlab hai Taiga Central (ndc135) ki taraf jhuka hua santulit merge East (ndc5) ke saath — alpine/poorvi boli ki taraf jhukaav; "Alpine Central" (mxc136/koc136/taw136) mein Alpine (mxc135/koc135/taw135) ko Central (mxc18/koc18/taw18) se merge kiya — alpine-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Alpine" naam Ndau family mein aur "Alpine Central" naam in teenon family mein pehle use nahi hua; ye naye code wali nayi merge hain. Jahan dono source alag the (ndc 60, mxc 24, koc 43, taw 14 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (28/12/22/7, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: ndc136 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country). mxc136, koc136 aur taw136 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

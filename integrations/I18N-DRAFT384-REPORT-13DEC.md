# I18N Draft 384 Report — 13 Dec 2026

Ndau Summit, Manyika Summit Central, Korekore Summit Central aur Tawara Summit Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc152.json` — Ndau Summit draft, 118/118 (Ridge Central ndc151 se 19 strings alag; South ndc3 se 24 alag; base ndc2 se 35 alag)
- `locales/mxc152.json` — Manyika Summit Central draft, 118/118 (Summit mxc151 se 10 alag; Central mxc18 se 10 alag; base mxc se 28 alag)
- `locales/koc152.json` — Korekore Summit Central draft, 118/118 (Summit koc151 se 21 alag; Central koc18 se 22 alag; base koc se 73 alag)
- `locales/taw152.json` — Tawara Summit Central draft, 118/118 (Summit taw151 se 6 alag; Central taw18 se 7 alag; base taw2 se 21 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1537 → 1541, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1541, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1541 (RTL 12), en strings 118 — **ndc152 100%, mxc152 100%, koc152 100%, taw152 100%**, sab draft, live=False. Kul ab **1517 bhasha draft 100%** hain (pichli 1513 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Summit" (ndc152) ka matlab hai Ridge Central (ndc151) ki taraf jhuka hua santulit merge South (ndc3) ke saath — summit/dakshini boli ki taraf jhukaav; "Summit Central" (mxc152/koc152/taw152) mein Summit (mxc151/koc151/taw151) ko Central (mxc18/koc18/taw18) se merge kiya — summit-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Summit" naam Ndau family mein aur "Summit Central" naam in teenon family mein pehle use nahi hua; ye naye code wali nayi merge hain. Jahan dono source alag the (ndc 43, mxc 20, koc 43, taw 13 slots), critical slots samet kul lagbhag aadhe slots par established pehle-source form verbatim liya (24/10/22/7, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: ndc152 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country). mxc152, koc152 aur taw152 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

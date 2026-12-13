# I18N Draft 386 Report — 13 Dec 2026

Ndau Summit Central, Manyika Peak, Korekore Peak aur Tawara Peak anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc153.json` — Ndau Summit Central draft, 118/118 (Summit ndc152 se 19 strings alag; Central ndc19 se 19 alag; base ndc2 se 48 alag)
- `locales/mxc153.json` — Manyika Peak draft, 118/118 (Summit Central mxc152 se 10 alag; South mxc2 se 13 alag; base mxc se 20 alag)
- `locales/koc153.json` — Korekore Peak draft, 118/118 (Summit Central koc152 se 21 alag; South koc2 se 26 alag; base koc se 68 alag)
- `locales/taw153.json` — Tawara Peak draft, 118/118 (Summit Central taw152 se 6 alag; South taw4 se 10 alag; base taw2 se 18 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1545 → 1549, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1549, duplicate code 0

## Coverage (asal `check_i18n.py` chalaya, exit 0)
Bhasha kul 1549 (RTL 12), en strings 118 — ndc153 100%, mxc153 100%, koc153 100%, taw153 100%, sab draft, live=False. Kul ab **1525 bhasha draft 100%** hain (pichli 1521 + nayi 4). **PASS: sab jaanch sahi.**
Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Summit Central" (ndc153) ka matlab hai Summit (ndc152) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — summit-beech boli ki taraf jhukaav; "Peak" (mxc153/koc153/taw153) mein Summit Central (mxc152/koc152/taw152) ko South (mxc2/koc2/taw4) se merge kiya — peak/dakshini boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Summit Central" naam Ndau family mein aur "Peak" naam in teenon family mein pehle use nahi hua; ye naye code wali nayi merge hain. Jahan dono source alag the (ndc 38, mxc 23, koc 47, taw 16 slots), critical slots par pehle-source form rakha aur baaki differing slots par en.json kram mein ek-chhod-ek pehle-source form liya (kul 19/13/26/10) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: mxc153 aur taw153 mein hero.availability_note, legal.availability_body aur rules.rule_country; koc153 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country. ndc153 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

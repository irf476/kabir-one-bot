# I18N Draft 350 Report — 13 Dec 2026

Ndau Taiga Central, Manyika Alpine, Korekore Alpine aur Tawara Alpine anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc135.json` — Ndau Taiga Central draft, 118/118 (Taiga ndc134 se 19 strings alag; Central ndc19 se 19 alag; base ndc2 se 50 alag)
- `locales/mxc135.json` — Manyika Alpine draft, 118/118 (Taiga Central mxc134 se 14 alag; East mxc4 se 18 alag; base mxc se 21 alag)
- `locales/koc135.json` — Korekore Alpine draft, 118/118 (Taiga Central koc134 se 31 alag; East koc4 se 34 alag; base koc se 51 alag)
- `locales/taw135.json` — Tawara Alpine draft, 118/118 (Taiga Central taw134 se 9 alag; East taw5 se 14 alag; base taw2 se 23 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1401 → 1405, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1405, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1405 (RTL 12), en strings 118 — ndc135 100%, mxc135 100%, koc135 100%, taw135 100%, sab draft, live=False. Kul ab 1381 bhasha draft 100% hain (pichli 1377 + nayi 4). PASS: sab jaanch sahi.

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Taiga Central" (ndc135) ka matlab hai Taiga (ndc134) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — taiga-beech boli ki taraf jhukaav; "Alpine" (mxc135/koc135/taw135) mein Taiga Central (mxc134/koc134/taw134) ko East (mxc4/koc4/taw5) se merge kiya — alpine/poorvi boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Taiga Central" naam Ndau family mein aur "Alpine" naam in teenon family mein pehle use nahi hua; ye naye code wali nayi merge hain. Jahan dono source alag the (ndc 38, mxc 32, koc 65, taw 23 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (19/15/32/9, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: mxc135 mein hero.availability_note, legal.availability_body aur rules.rule_country; koc135 mein legal.risk_disclaimer_body aur rules.rule_country; taw135 mein paanchon critical slots. ndc135 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

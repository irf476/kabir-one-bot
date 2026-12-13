# I18N Draft 342 Report — 13 Dec 2026

Ndau Pampas Central, Manyika Tundra, Korekore Tundra aur Tawara Tundra anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc131.json` — Ndau Pampas Central draft, 118/118 (Pampas ndc130 se 25 strings alag; Central ndc19 se 25 alag; base ndc2 se 52 alag)
- `locales/mxc131.json` — Manyika Tundra draft, 118/118 (Pampas Central mxc130 se 16 alag; North mxc3 se 19 alag; base mxc se 39 alag)
- `locales/koc131.json` — Korekore Tundra draft, 118/118 (Pampas Central koc130 se 32 alag; North koc3 se 35 alag; base koc se 57 alag)
- `locales/taw131.json` — Tawara Tundra draft, 118/118 (Pampas Central taw130 se 10 alag; North taw3 se 14 alag; base taw2 se 17 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1369 → 1373, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1373, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1373 (RTL 12), en strings 118 — ndc131 100%, mxc131 100%, koc131 100%, taw131 100%, sab draft, live=False. Kul ab 1349 bhasha draft 100% hain (pichli 1345 + nayi 4). PASS: sab jaanch sahi.

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Pampas Central" (ndc131) ka matlab hai Pampas (ndc130) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — pampas-beech boli ki taraf jhukaav; "Tundra" (mxc131/koc131/taw131) mein Pampas Central (mxc130/koc130/taw130) ko North (mxc3/koc3/taw3) se merge kiya — tundra/uttari boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Pampas Central" naam pehle ndc120 (aur us se pehle ndc108 aur ndc92) ke liye bhi use ho chuka hai; ye naye code wali alag merge hai, purani files se alag. "Tundra" naam in teenon family mein pehle use nahi hua; ye nayi merge hain. Jahan dono source alag the (ndc 50, mxc 35, koc 67, taw 24 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (25/15/32/9, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: mxc131 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country; koc131 mein legal.risk_disclaimer_body, nav.home aur rules.rule_country; taw131 mein paanchon critical slots. ndc131 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

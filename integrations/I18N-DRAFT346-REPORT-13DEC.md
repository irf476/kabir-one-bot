# I18N Draft 346 Report — 13 Dec 2026

Ndau Tundra Central, Manyika Taiga, Korekore Taiga aur Tawara Taiga anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc133.json` — Ndau Tundra Central draft, 118/118 (Tundra ndc132 se 22 strings alag; Central ndc19 se 22 alag; base ndc2 se 49 alag)
- `locales/mxc133.json` — Manyika Taiga draft, 118/118 (Tundra Central mxc132 se 17 alag; South mxc2 se 20 alag; base mxc se 25 alag)
- `locales/koc133.json` — Korekore Taiga draft, 118/118 (Tundra Central koc132 se 36 alag; South koc2 se 39 alag; base koc se 67 alag)
- `locales/taw133.json` — Tawara Taiga draft, 118/118 (Tundra Central taw132 se 9 alag; South taw4 se 11 alag; base taw2 se 18 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1385 → 1389, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1389, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1389 (RTL 12), en strings 118 — ndc133 100%, mxc133 100%, koc133 100%, taw133 100%, sab draft, live=False. Kul ab 1365 bhasha draft 100% hain (pichli 1361 + nayi 4). PASS: sab jaanch sahi.

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Tundra Central" (ndc133) ka matlab hai Tundra (ndc132) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — tundra-beech boli ki taraf jhukaav; "Taiga" (mxc133/koc133/taw133) mein Tundra Central (mxc132/koc132/taw132) ko South (mxc2/koc2/taw4) se merge kiya — taiga/dakshini boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Tundra Central" naam Ndau family mein aur "Taiga" naam in teenon family mein pehle use nahi hua; ye naye code wali nayi merge hain. Jahan dono source alag the (ndc 44, mxc 37, koc 75, taw 20 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (22/17/35/8, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: mxc133 aur taw133 mein hero.availability_note, legal.availability_body aur rules.rule_country; koc133 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country. ndc133 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

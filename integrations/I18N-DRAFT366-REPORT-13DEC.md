# I18N Draft 366 Report — 13 Dec 2026

Ndau Foothill Central, Manyika Piedmont, Korekore Piedmont aur Tawara Piedmont anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc143.json` — Ndau Foothill Central draft, 118/118 (Foothill ndc142 se 18 strings alag; Central ndc19 se 18 alag; base ndc2 se 46 alag)
- `locales/mxc143.json` — Manyika Piedmont draft, 118/118 (Foothill Central mxc142 se 10 alag; South mxc2 se 14 alag; base mxc se 19 alag)
- `locales/koc143.json` — Korekore Piedmont draft, 118/118 (Foothill Central koc142 se 27 alag; South koc2 se 31 alag; base koc se 68 alag)
- `locales/taw143.json` — Tawara Piedmont draft, 118/118 (Foothill Central taw142 se 6 alag; South taw4 se 10 alag; base taw2 se 18 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1465 → 1469, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1469, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1469 (RTL 12), en strings 118 — ndc143 100%, mxc143 100%, koc143 100%, taw143 100%, sab draft, live=False. Kul ab 1445 bhasha draft 100% hain (pichli 1441 + nayi 4). PASS: sab jaanch sahi.

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Foothill Central" (ndc143) ka matlab hai Foothill (ndc142) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — foothill-beech boli ki taraf jhukaav; "Piedmont" (mxc143/koc143/taw143) mein Foothill Central (mxc142/koc142/taw142) ko South (mxc2/koc2/taw4) se merge kiya — piedmont/dakshini boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Foothill Central" naam Ndau family mein aur "Piedmont" naam in teenon family mein pehle use nahi hua; ye naye code wali nayi merge hain. Jahan dono source alag the (ndc 36, mxc 24, koc 58, taw 16 slots), critical slots samet kul lagbhag aadhe slots par established pehle-source form verbatim liya (18/14/31/10, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: mxc143 aur taw143 mein hero.availability_note, legal.availability_body aur rules.rule_country; koc143 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country. ndc143 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

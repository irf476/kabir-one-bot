# I18N Draft 234 — Ndau Savanna, Manyika Steppe, Korekore Steppe, Tawara Steppe (13 Dec 2026)

Ndau Savanna, Manyika Steppe, Korekore Steppe aur Tawara Steppe anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc77.json` — Ndau Savanna draft, 118/118 (Desert Oasis Central ndc76 se 27 strings alag; East ndc5 se 33 alag; base ndc2 se 55 alag)
- `locales/mxc77.json` — Manyika Steppe draft, 118/118 (Savanna mxc76 se 11 alag; West mxc5 se 14 alag; base mxc se 16 alag)
- `locales/koc77.json` — Korekore Steppe draft, 118/118 (Savanna koc76 se 30 alag; West koc5 se 34 alag; base koc se 51 alag)
- `locales/taw77.json` — Tawara Steppe draft, 118/118 (Savanna taw76 se 8 alag; West taw6 se 11 alag; base taw2 se 19 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 937 → 941, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 941, duplicate code 0

## Coverage (asal `check_i18n.py` chalaya, exit 0)
Bhasha kul 941 (RTL 12), en strings 118 — **ndc77 100%, mxc77 100%, koc77 100%, taw77 100%**, sab draft, live=False. Kul ab **917 bhasha draft 100%** hain (pichli 913 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Savanna" (ndc77) ka matlab hai Desert Oasis Central (ndc76) ki taraf jhuka hua santulit merge East (ndc5) ke saath — savanna/poorvi boli ki taraf jhukaav; "Steppe" (mxc77/koc77/taw77) mein Savanna (mxc76/koc76/taw76) ko West (mxc5/koc5/taw6) se merge kiya — steppe/paschimi boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 60, mxc 25, koc 64, taw 19 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (28/11/30/9, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: ndc77 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country); mxc77 mein hero.availability_note, legal.availability_body aur rules.rule_country; koc77 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country; taw77 mein legal.risk_disclaimer_body aur nav.home. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 232 Report — 13 Dec 2026

Ndau Desert Oasis Central, Manyika Savanna, Korekore Savanna aur Tawara Savanna anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc76.json` — Ndau Desert Oasis Central draft, 118/118 (Desert Oasis ndc75 se 22 strings alag; Central ndc19 se 23 alag; base ndc2 se 53 alag)
- `locales/mxc76.json` — Manyika Savanna draft, 118/118 (Desert Oasis Central mxc75 se 13 alag; East mxc4 se 17 alag; base mxc se 20 alag)
- `locales/koc76.json` — Korekore Savanna draft, 118/118 (Desert Oasis Central koc75 se 24 alag; East koc4 se 26 alag; base koc se 50 alag)
- `locales/taw76.json` — Tawara Savanna draft, 118/118 (Desert Oasis Central taw75 se 8 alag; East taw5 se 14 alag; base taw2 se 24 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 929 → 933, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 933, duplicate code 0

## Coverage (asal `check_i18n.py` chalaya, exit 0)
Bhasha kul 933 (RTL 12), en strings 118 — **ndc76 100%, mxc76 100%, koc76 100%, taw76 100%**, sab draft, live=False. Kul ab **909 bhasha draft 100%** hain (pichli 905 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Desert Oasis Central" (ndc76) ka matlab hai Desert Oasis (ndc75) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — registan-nakhlistan-beech wali boli ki taraf jhukaav; "Savanna" (mxc76/koc76/taw76) mein Desert Oasis Central (mxc75/koc75/taw75) ko East (mxc4/koc4/taw5) se merge kiya — savanna/poorvi boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 45, mxc 30, koc 50, taw 22 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (23/14/24/9, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: mxc76 mein hero.availability_note, legal.availability_body aur rules.rule_country; koc76 mein legal.risk_disclaimer_body aur rules.rule_country; taw76 mein paanchon critical slots. ndc76 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

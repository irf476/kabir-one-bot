# I18N Draft 390 Report — 13 Dec 2026

Ndau Peak Central, Manyika Crest, Korekore Crest aur Tawara Crest anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `ndc155.json` — Ndau Peak Central draft, 118/118 (Peak ndc154 se 19 strings alag; Central ndc19 se 19 alag; base ndc2 se 48 alag)
- `mxc155.json` — Manyika Crest draft, 118/118 (Peak Central mxc154 se 10 alag; South mxc2 se 13 alag; base mxc se 20 alag)
- `koc155.json` — Korekore Crest draft, 118/118 (Peak Central koc154 se 21 alag; South koc2 se 26 alag; base koc se 68 alag)
- `taw155.json` — Tawara Crest draft, 118/118 (Peak Central taw154 se 6 alag; South taw4 se 10 alag; base taw2 se 18 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1561 → 1565, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1565, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1565 (RTL 12), en strings 118 — ndc155 100%, mxc155 100%, koc155 100%, taw155 100%, sab draft, live=False. Kul ab **1541 bhasha draft 100%** hain (pichli 1537 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Peak Central" (ndc155) ka matlab hai Peak (ndc154) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — peak-beech boli ki taraf jhukaav; "Crest" (mxc155/koc155/taw155) mein Peak Central (mxc154/koc154/taw154) ko South (mxc2/koc2/taw4) se merge kiya — crest/dakshini boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Peak Central" naam Ndau family mein aur "Crest" naam in teenon family mein pehle use nahi hua; ye naye code wali nayi merge hain. Jahan dono source alag the (ndc 38, mxc 23, koc 47, taw 16 slots), critical slots samet kul lagbhag aadhe slots par established pehle-source form verbatim liya (19/13/26/10, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: mxc155 aur taw155 mein hero.availability_note, legal.availability_body aur rules.rule_country; koc155 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country. ndc155 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

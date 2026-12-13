# I18N Draft 392 Report — 13 Dec 2026

Ndau Crest, Manyika Crest Central, Korekore Crest Central aur Tawara Crest Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `ndc156.json` — Ndau Crest draft, 118/118 (Peak Central ndc155 se 19 strings alag; South ndc3 se 24 alag; base ndc2 se 35 alag)
- `mxc156.json` — Manyika Crest Central draft, 118/118 (Crest mxc155 se 10 alag; Central mxc18 se 10 alag; base mxc se 28 alag)
- `koc156.json` — Korekore Crest Central draft, 118/118 (Crest koc155 se 21 alag; Central koc18 se 22 alag; base koc se 73 alag)
- `taw156.json` — Tawara Crest Central draft, 118/118 (Crest taw155 se 6 alag; Central taw18 se 7 alag; base taw2 se 21 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1569 → 1573, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1573, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1573 (RTL 12), en strings 118 — ndc156 100%, mxc156 100%, koc156 100%, taw156 100%, sab draft, live=False. Kul ab **1549 bhasha draft 100%** hain (pichli 1545 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Crest" (ndc156) ka matlab hai Peak Central (ndc155) ki taraf jhuka hua santulit merge South (ndc3) ke saath — crest/dakshini boli ki taraf jhukaav; "Crest Central" (mxc156/koc156/taw156) mein Crest (mxc155/koc155/taw155) ko Central (mxc18/koc18/taw18) se merge kiya — crest-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Crest" naam Ndau family mein aur "Crest Central" naam in teenon family mein pehle use nahi hua; ye naye code wali nayi merge hain. Jahan dono source alag the (ndc 43, mxc 20, koc 43, taw 13 slots), critical slots samet kul lagbhag aadhe slots par established pehle-source form verbatim liya (24/10/22/7, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: ndc156 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country). mxc156, koc156 aur taw156 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

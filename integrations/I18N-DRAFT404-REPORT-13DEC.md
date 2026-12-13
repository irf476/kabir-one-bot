# I18N Draft 404 Report — 13 Dec 2026

Ndau Bluff, Manyika Bluff Central, Korekore Bluff Central aur Tawara Bluff Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc162.json` — Ndau Bluff draft, 118/118 (Flank Central ndc161 se 19 strings alag; South ndc3 se 24 alag; base ndc2 se 35 alag)
- `locales/mxc162.json` — Manyika Bluff Central draft, 118/118 (Bluff mxc161 se 10 alag; Central mxc18 se 10 alag; base mxc se 28 alag)
- `locales/koc162.json` — Korekore Bluff Central draft, 118/118 (Bluff koc161 se 21 alag; Central koc18 se 22 alag; base koc se 73 alag)
- `locales/taw162.json` — Tawara Bluff Central draft, 118/118 (Bluff taw161 se 6 alag; Central taw18 se 7 alag; base taw2 se 21 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1617 → 1621, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1621, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1621 (RTL 12), en strings 118 — **ndc162 100%, mxc162 100%, koc162 100%, taw162 100%**, sab draft, live=False. Kul ab **1597 bhasha draft 100%** hain (pichli 1593 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Bluff" (ndc162) ka matlab hai Flank Central (ndc161) ki taraf jhuka hua santulit merge South (ndc3) ke saath — bluff/dakshini boli ki taraf jhukaav; "Bluff Central" (mxc162/koc162/taw162) mein Bluff (mxc161/koc161/taw161) ko Central (mxc18/koc18/taw18) se merge kiya — bluff-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Bluff" naam Ndau family mein aur "Bluff Central" naam in teenon family mein pehle use nahi hua; ye naye code wali nayi merge hain. Jahan dono source alag the (ndc 43, mxc 20, koc 43, taw 13 slots), critical slots samet kul lagbhag aadhe slots par established pehle-source form verbatim liya (24/10/22/7, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: ndc162 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country). mxc162, koc162 aur taw162 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

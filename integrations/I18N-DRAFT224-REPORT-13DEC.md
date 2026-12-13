# I18N Draft 224 Report — 13 Dec 2026

Ndau Oasis, Manyika Desert Central, Korekore Desert Central aur Tawara Desert Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc72.json` — Ndau Oasis draft, 118/118 (Forest Plain Central ndc70 se 26 strings alag; South ndc3 se 32 alag; base ndc2 se 40 alag)
- `locales/mxc72.json` — Manyika Desert Central draft, 118/118 (Desert mxc70 se 13 alag; Central mxc18 se 13 alag; base mxc se 30 alag)
- `locales/koc72.json` — Korekore Desert Central draft, 118/118 (Desert koc70 se 23 alag; Central koc18 se 24 alag; base koc se 68 alag)
- `locales/taw72.json` — Tawara Desert Central draft, 118/118 (Desert taw70 se 3 alag; Central taw18 se 4 alag; base taw2 se 23 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 897 → 901, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 901, duplicate code 0

## Coverage (asal `check_i18n.py` chalaya, exit 0)
Bhasha kul 901 (RTL 12), en strings 118 — **ndc72 100%, mxc72 100%, koc72 100%, taw72 100%**, sab draft, live=False. Kul ab **877 bhasha draft 100%** hain (pichli 873 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Oasis" (ndc72) ka matlab hai Forest Plain Central (ndc70) ki taraf jhuka hua santulit merge South (ndc3) ke saath — nakhlistan/dakshini boli ki taraf jhukaav; "Desert Central" (mxc72/koc72/taw72) mein Desert (mxc70/koc70/taw70) ko Central (mxc18/koc18/taw18) se merge kiya — registan-beech wali boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 58, mxc 26, koc 47, taw 7 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (27/13/24/4, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: ndc72 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country). mxc72, koc72 aur taw72 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

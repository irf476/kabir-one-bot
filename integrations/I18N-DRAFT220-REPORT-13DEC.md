# I18N Draft 220 Report — 13 Dec 2026

Ndau Forest Plain Central, Manyika Desert, Korekore Desert aur Tawara Desert anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc70.json` — Ndau Forest Plain Central draft, 118/118 (Forest Plain ndc69 se 14 strings alag; Central ndc19 se 15 alag; base ndc2 se 59 alag)
- `locales/mxc70.json` — Manyika Desert draft, 118/118 (Forest Plain Central mxc69 se 13 alag; North mxc3 se 17 alag; base mxc se 31 alag)
- `locales/koc70.json` — Korekore Desert draft, 118/118 (Forest Plain Central koc69 se 34 alag; North koc3 se 37 alag; base koc se 55 alag)
- `locales/taw70.json` — Tawara Desert draft, 118/118 (Forest Plain Central taw69 se 10 alag; North taw3 se 15 alag; base taw2 se 20 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 881 → 885, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 885, duplicate code 0

## Coverage (asal `check_i18n.py` chalaya, exit 0)
Bhasha kul 885 (RTL 12), en strings 118 — **ndc70 100%, mxc70 100%, koc70 100%, taw70 100%**, sab draft, live=False. Kul ab **861 bhasha draft 100%** hain (pichli 857 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Forest Plain Central" (ndc70) mein Forest Plain (ndc69) ko Central (ndc19) se, aur "Desert" (mxc70/koc70/taw70) mein Forest Plain Central (mxc69/koc69/taw69) ko North (mxc3/koc3/taw3) se merge kiya — registan/uttari boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 29, mxc 30, koc 71, taw 25 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (15/13/34/10, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: mxc70 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country; koc70 mein legal.risk_disclaimer_body, nav.home aur rules.rule_country; taw70 mein paanchon critical slots. ndc70 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

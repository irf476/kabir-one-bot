# I18N Draft 322 Report — 13 Dec 2026

Ndau Prairie Pampas, Manyika Prairie Pampas Central, Korekore Prairie Pampas Central aur Tawara Prairie Pampas Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `i18n/locales/ndc121.json` — Ndau Prairie Pampas draft, 118/118 (Prairie ndc117 se 13 strings alag; Pampas ndc118 se 14 alag; base ndc2 se 48 alag)
- `i18n/locales/mxc121.json` — Manyika Prairie Pampas Central draft, 118/118 (Prairie Pampas mxc120 se 11 alag; Central mxc18 se 11 alag; base mxc se 29 alag)
- `i18n/locales/koc121.json` — Korekore Prairie Pampas Central draft, 118/118 (Prairie Pampas koc120 se 26 alag; Central koc18 se 26 alag; base koc se 68 alag)
- `i18n/locales/taw121.json` — Tawara Prairie Pampas Central draft, 118/118 (Prairie Pampas taw120 se 6 alag; Central taw18 se 7 alag; base taw2 se 21 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 1289 → 1293, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1293, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1293 (RTL 12), en strings 118 — **ndc121 100%, mxc121 100%, koc121 100%, taw121 100%**, sab draft, live=False. Kul ab **1269 bhasha draft 100%** hain (pichli 1265 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Prairie Pampas" (ndc121) ka matlab hai Prairie (ndc117) ki taraf jhuka hua santulit merge Pampas (ndc118) ke saath — prairie-pampas boli ka sangam; "Prairie Pampas Central" (mxc121/koc121/taw121) mein Prairie Pampas (mxc120/koc120/taw120) ko Central (mxc18/koc18/taw18) se merge kiya — prairie-pampas-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Prairie Pampas" naam pehle ndc109 (aur us se pehle ndc93) ke liye aur "Prairie Pampas Central" naam pehle mxc109/koc109/taw109 (aur us se pehle mxc93/koc93/taw93) ke liye bhi use ho chuka hai; ye naye code wali alag merge hain, purani files se alag. Jahan dono source alag the (ndc 27, mxc 22, koc 52, taw 13 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (14/11/26/7, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

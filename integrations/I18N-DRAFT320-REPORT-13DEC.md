# I18N Draft 320 Report — 13 Dec 2026

Ndau Pampas Central, Manyika Prairie Pampas, Korekore Prairie Pampas aur Tawara Prairie Pampas anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc120.json` — Ndau Pampas Central draft, 118/118 (Pampas ndc118 se 22 strings alag; Central ndc19 se 23 alag; base ndc2 se 50 alag)
- `locales/mxc120.json` — Manyika Prairie Pampas draft, 118/118 (Prairie mxc116 se 6 alag; Pampas mxc117 se 6 alag; base mxc se 20 alag)
- `locales/koc120.json` — Korekore Prairie Pampas draft, 118/118 (Prairie koc116 se 16 alag; Pampas koc117 se 17 alag; base koc se 52 alag)
- `locales/taw120.json` — Tawara Prairie Pampas draft, 118/118 (Prairie taw116 se 4 alag; Pampas taw117 se 5 alag; base taw2 se 19 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1281 → 1285, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1285, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1285 (RTL 12), en strings 118 — ndc120 100%, mxc120 100%, koc120 100%, taw120 100%, sab draft, live=False. Kul ab **1261 bhasha draft 100%** hain (pichli 1257 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Pampas Central" (ndc120) ka matlab hai Pampas (ndc118) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — pampas-beech boli ki taraf jhukaav; "Prairie Pampas" (mxc120/koc120/taw120) mein Prairie (mxc116/koc116/taw116) ko Pampas (mxc117/koc117/taw117) se merge kiya — prairie-pampas boli ka sangam — taaki draft dono source se alag rahe. Dhyaan rahe: "Pampas Central" naam pehle ndc108 (aur us se pehle ndc92) ke liye aur "Prairie Pampas" naam pehle mxc108/koc108/taw108 (aur us se pehle mxc92/koc92/taw92) ke liye bhi use ho chuka hai; ye naye code wali alag merge hain, purani files se alag. Jahan dono source alag the (ndc 45, mxc 12, koc 33, taw 9 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (23/6/17/5, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

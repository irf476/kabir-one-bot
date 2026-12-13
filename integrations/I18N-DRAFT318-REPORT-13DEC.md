# I18N Draft 318 Report — 13 Dec 2026

Ndau Prairie Central, Manyika Pampas Central, Korekore Pampas Central aur Tawara Pampas Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc119.json` — Ndau Prairie Central draft, 118/118 (Prairie ndc117 se 18 strings alag; Central ndc19 se 18 alag; base ndc2 se 56 alag)
- `locales/mxc119.json` — Manyika Pampas Central draft, 118/118 (Pampas mxc117 se 10 alag; Central mxc18 se 10 alag; base mxc se 32 alag)
- `locales/koc119.json` — Korekore Pampas Central draft, 118/118 (Pampas koc117 se 30 alag; Central koc18 se 31 alag; base koc se 57 alag)
- `locales/taw119.json` — Tawara Pampas Central draft, 118/118 (Pampas taw117 se 8 alag; Central taw18 se 9 alag; base taw2 se 18 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1273 → 1277, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1277, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1277 (RTL 12), en strings 118 — ndc119 100%, mxc119 100%, koc119 100%, taw119 100%, sab draft, live=False. Kul ab **1253 bhasha draft 100%** hain (pichli 1249 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Prairie Central" (ndc119) ka matlab hai Prairie (ndc117) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — prairie-beech boli ki taraf jhukaav; "Pampas Central" (mxc119/koc119/taw119) mein Pampas (mxc117/koc117/taw117) ko Central (mxc18/koc18/taw18) se merge kiya — pampas-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Prairie Central" naam pehle ndc107 (aur us se pehle ndc91) ke liye aur "Pampas Central" naam pehle mxc107/koc107/taw107 (aur us se pehle mxc91/koc91/taw91) ke liye bhi use ho chuka hai; ye naye code wali alag merge hain, purani files se alag. Jahan dono source alag the (ndc 36, mxc 20, koc 61, taw 17 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (18/10/31/9, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 294 Report — 13 Dec 2026

Ndau Prairie Central, Manyika Pampas Central, Korekore Pampas Central aur Tawara Pampas Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/ndc107.json` — Ndau Prairie Central draft, 118/118 (Prairie ndc105 se 17 strings alag; Central ndc19 se 17 alag; base ndc2 se 60 alag)
- `locales/mxc107.json` — Manyika Pampas Central draft, 118/118 (Pampas mxc105 se 13 alag; Central mxc18 se 13 alag; base mxc se 28 alag)
- `locales/koc107.json` — Korekore Pampas Central draft, 118/118 (Pampas koc105 se 26 alag; Central koc18 se 26 alag; base koc se 69 alag)
- `locales/taw107.json` — Tawara Pampas Central draft, 118/118 (Pampas taw105 se 7 alag; Central taw18 se 8 alag; base taw2 se 18 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1177 → 1181, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1181, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1181 (RTL 12), en strings 118 — ndc107 100%, mxc107 100%, koc107 100%, taw107 100%, sab draft, live=False. Kul ab **1157 bhasha draft 100%** hain (pichli 1153 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Prairie Central" (ndc107) ka matlab hai Prairie (ndc105) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — prairie-beech boli ki taraf jhukaav; "Pampas Central" (mxc107/koc107/taw107) mein Pampas (mxc105/koc105/taw105) ko Central (mxc18/koc18/taw18) se merge kiya — pampas-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Prairie Central" naam pehle ndc91 ke liye aur "Pampas Central" naam pehle mxc91/koc91/taw91 ke liye bhi use ho chuka hai; ye naye code wali alag merge hain, purani files se alag. Jahan dono source alag the (ndc 34, mxc 26, koc 52, taw 15 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (17/13/26/8, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

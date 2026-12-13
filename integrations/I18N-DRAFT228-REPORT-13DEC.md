# I18N Draft 228 Report — 13 Dec 2026

Ndau Oasis Central, Manyika Desert Oasis, Korekore Desert Oasis aur Tawara Desert Oasis anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc74.json` — Ndau Oasis Central draft, 118/118 (Oasis ndc72 se 16 strings alag; Central ndc19 se 17 alag; base ndc2 se 48 alag)
- `locales/mxc74.json` — Manyika Desert Oasis draft, 118/118 (Desert mxc70 se 10 alag; Oasis mxc71 se 11 alag; base mxc se 27 alag)
- `locales/koc74.json` — Korekore Desert Oasis draft, 118/118 (Desert koc70 se 30 alag; Oasis koc71 se 30 alag; base koc se 63 alag)
- `locales/taw74.json` — Tawara Desert Oasis draft, 118/118 (Desert taw70 se 6 alag; Oasis taw71 se 7 alag; base taw2 se 21 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 913 → 917, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 917, duplicate code 0

## Coverage (asal `check_i18n.py` chalaya, exit 0)
Bhasha kul 917 (RTL 12), en strings 118 — **ndc74 100%, mxc74 100%, koc74 100%, taw74 100%**, sab draft, live=False. Kul ab **893 bhasha draft 100%** hain (pichli 889 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Oasis Central" (ndc74) ka matlab hai Oasis (ndc72) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — nakhlistan-beech wali boli ki taraf jhukaav; "Desert Oasis" (mxc74/koc74/taw74) mein Desert (mxc70/koc70/taw70) ko Oasis (mxc71/koc71/taw71) se merge kiya — registan-nakhlistan boli ka sangam — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 33, mxc 21, koc 60, taw 13 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (17/11/30/7, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

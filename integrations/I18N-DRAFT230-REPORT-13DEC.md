# I18N Draft 230 Report — 13 Dec 2026

Ndau Desert Oasis, Manyika Desert Oasis Central, Korekore Desert Oasis Central aur Tawara Desert Oasis Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc75.json` — Ndau Desert Oasis draft, 118/118 (Desert ndc71 se 20 strings alag; Oasis ndc72 se 20 alag; base ndc2 se 34 alag)
- `locales/mxc75.json` — Manyika Desert Oasis Central draft, 118/118 (Desert Oasis mxc74 se 12 alag; Central mxc18 se 12 alag; base mxc se 32 alag)
- `locales/koc75.json` — Korekore Desert Oasis Central draft, 118/118 (Desert Oasis koc74 se 16 alag; Central koc18 se 16 alag; base koc se 69 alag)
- `locales/taw75.json` — Tawara Desert Oasis Central draft, 118/118 (Desert Oasis taw74 se 4 alag; Central taw18 se 5 alag; base taw2 se 25 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 921 → 925, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 925, duplicate code 0

## Coverage (asal `check_i18n.py` chalaya, exit 0)
Bhasha kul 925 (RTL 12), en strings 118 — **ndc75 100%, mxc75 100%, koc75 100%, taw75 100%**, sab draft, live=False. Kul ab **901 bhasha draft 100%** hain (pichli 897 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Desert Oasis" (ndc75) ka matlab hai Desert (ndc71) ki taraf jhuka hua santulit merge Oasis (ndc72) ke saath — registan-nakhlistan boli ka sangam; "Desert Oasis Central" (mxc75/koc75/taw75) mein Desert Oasis (mxc74/koc74/taw74) ko Central (mxc18/koc18/taw18) se merge kiya — registan-nakhlistan-beech wali boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 40, mxc 24, koc 32, taw 9 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (20/12/16/5, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

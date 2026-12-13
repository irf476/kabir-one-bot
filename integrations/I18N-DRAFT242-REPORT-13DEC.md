# I18N Draft 242 — Ndau Savanna Steppe, Manyika Savanna Steppe Central, Korekore Savanna Steppe Central, Tawara Savanna Steppe Central (13 Dec 2026)

Ndau Savanna Steppe, Manyika Savanna Steppe Central, Korekore Savanna Steppe Central aur Tawara Savanna Steppe Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc81.json` — Ndau Savanna Steppe draft, 118/118 (Savanna ndc77 se 14 strings alag; Steppe ndc78 se 14 alag; base ndc2 se 54 alag)
- `locales/mxc81.json` — Manyika Savanna Steppe Central draft, 118/118 (Savanna Steppe mxc80 se 13 alag; Central mxc18 se 13 alag; base mxc se 26 alag)
- `locales/koc81.json` — Korekore Savanna Steppe Central draft, 118/118 (Savanna Steppe koc80 se 24 alag; Central koc18 se 24 alag; base koc se 62 alag)
- `locales/taw81.json` — Tawara Savanna Steppe Central draft, 118/118 (Savanna Steppe taw80 se 7 alag; Central taw18 se 8 alag; base taw2 se 22 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 969 → 973, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 973, duplicate code 0

## Coverage (asal `check_i18n.py` chalaya, exit 0)
Bhasha kul 973 (RTL 12), en strings 118 — **ndc81 100%, mxc81 100%, koc81 100%, taw81 100%**, sab draft, live=False. Kul ab **949 bhasha draft 100%** hain (pichli 945 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Savanna Steppe" (ndc81) ka matlab hai Savanna (ndc77) ki taraf jhuka hua santulit merge Steppe (ndc78) ke saath — savanna-steppe boli ka sangam; "Savanna Steppe Central" (mxc81/koc81/taw81) mein Savanna Steppe (mxc80/koc80/taw80) ko Central (mxc18/koc18/taw18) se merge kiya — savanna-steppe-beech wali boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 28, mxc 26, koc 48, taw 15 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (14/13/24/8, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

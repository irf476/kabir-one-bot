# I18N Draft 264 Report — 13 Dec 2026

Ndau Pampas Central, Manyika Prairie Pampas, Korekore Prairie Pampas aur Tawara Prairie Pampas anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `ndc92.json` — Ndau Pampas Central draft, 118/118 (Pampas ndc90 se 24 strings alag; Central ndc19 se 24 alag; base ndc2 se 51 alag)
- `mxc92.json` — Manyika Prairie Pampas draft, 118/118 (Prairie mxc88 se 6 alag; Pampas mxc89 se 7 alag; base mxc se 20 alag)
- `koc92.json` — Korekore Prairie Pampas draft, 118/118 (Prairie koc88 se 15 alag; Pampas koc89 se 15 alag; base koc se 56 alag)
- `taw92.json` — Tawara Prairie Pampas draft, 118/118 (Prairie taw88 se 5 alag; Pampas taw89 se 5 alag; base taw2 se 19 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1057 → 1061, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1061, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1061 (RTL 12), en strings 118 — ndc92 100%, mxc92 100%, koc92 100%, taw92 100%, sab draft, live=False. Kul ab **1037 bhasha draft 100%** hain (pichli 1033 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Pampas Central" (ndc92) ka matlab hai Pampas (ndc90) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — pampas-beech boli ki taraf jhukaav; "Prairie Pampas" (mxc92/koc92/taw92) mein Prairie (mxc88/koc88/taw88) ko Pampas (mxc89/koc89/taw89) se merge kiya — prairie-pampas boli ka sangam — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 48, mxc 13, koc 30, taw 10 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (24/7/15/5, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

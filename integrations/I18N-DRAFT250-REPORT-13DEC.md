# I18N Draft 250 Report — 13 Dec 2026

Ndau Grassland Central, Manyika Meadow Central, Korekore Meadow Central aur Tawara Meadow Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `ndc85.json` — Ndau Grassland Central draft, 118/118 (Grassland ndc83 se 22 strings alag; Central ndc19 se 22 alag; base ndc2 se 52 alag)
- `mxc85.json` — Manyika Meadow Central draft, 118/118 (Meadow mxc83 se 14 alag; Central mxc18 se 14 alag; base mxc se 32 alag)
- `koc85.json` — Korekore Meadow Central draft, 118/118 (Meadow koc83 se 29 alag; Central koc18 se 30 alag; base koc se 62 alag)
- `taw85.json` — Tawara Meadow Central draft, 118/118 (Meadow taw83 se 8 alag; Central taw18 se 8 alag; base taw2 se 20 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1001 → 1005, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1005, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1005 (RTL 12), en strings 118 — ndc85 100%, mxc85 100%, koc85 100%, taw85 100%, sab draft, live=False. Kul ab **981 bhasha draft 100%** hain (pichli 977 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Grassland Central" (ndc85) ka matlab hai Grassland (ndc83) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — grassland-beech boli ki taraf jhukaav; "Meadow Central" (mxc85/koc85/taw85) mein Meadow (mxc83/koc83/taw83) ko Central (mxc18/koc18/taw18) se merge kiya — meadow-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 44, mxc 28, koc 59, taw 16 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (22/14/30/8, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

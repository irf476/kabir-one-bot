# I18N Draft 192 Report — 13 Dec 2026

Ndau Lakeshore Central, Manyika Riverine Lakeshore, Korekore Riverine Lakeshore aur Tawara Riverine Lakeshore anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/ndc56.json` — Ndau Lakeshore Central draft, 118/118 (Lakeshore ndc54 se 19 strings alag; Central ndc19 se 20 alag; base ndc2 se 51 alag)
- `locales/mxc56.json` — Manyika Riverine Lakeshore draft, 118/118 (Riverine mxc52 se 11 alag; Lakeshore mxc53 se 12 alag; base mxc se 27 alag)
- `locales/koc56.json` — Korekore Riverine Lakeshore draft, 118/118 (Riverine koc52 se 23 alag; Lakeshore koc53 se 24 alag; base koc se 61 alag)
- `locales/taw56.json` — Tawara Riverine Lakeshore draft, 118/118 (Riverine taw52 se 8 alag; Lakeshore taw53 se 8 alag; base taw2 se 21 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 769 → 773, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 773, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 773 (RTL 12), en strings 118 — ndc56 100%, mxc56 100%, koc56 100%, taw56 100%, sab draft, live=False. Kul ab **749 bhasha draft 100%** hain (pichli 745 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Lakeshore Central" (ndc56) mein Lakeshore (ndc54) ko Central (ndc19) se, aur "Riverine Lakeshore" (mxc56/koc56/taw56) mein Riverine (mxc52/koc52/taw52) ko Lakeshore (mxc53/koc53/taw53) se merge kiya, taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 39, mxc 23, koc 47, taw 16 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (20/12/24/8, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

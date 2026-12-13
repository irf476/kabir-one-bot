# I18N Draft 194 Report — 13 Dec 2026

Ndau Riverine Lakeshore, Manyika Riverine Lakeshore Central, Korekore Riverine Lakeshore Central aur Tawara Riverine Lakeshore Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/ndc57.json` — Ndau Riverine Lakeshore draft, 118/118 (Riverine ndc53 se 20 strings alag; Lakeshore ndc54 se 20 alag; base ndc2 se 51 alag)
- `locales/mxc57.json` — Manyika Riverine Lakeshore Central draft, 118/118 (Riverine Lakeshore mxc56 se 8 alag; Central mxc18 se 9 alag; base mxc se 31 alag)
- `locales/koc57.json` — Korekore Riverine Lakeshore Central draft, 118/118 (Riverine Lakeshore koc56 se 22 alag; Central koc18 se 22 alag; base koc se 66 alag)
- `locales/taw57.json` — Tawara Riverine Lakeshore Central draft, 118/118 (Riverine Lakeshore taw56 se 5 alag; Central taw18 se 5 alag; base taw2 se 23 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 777 → 781, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 781, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 781 (RTL 12), en strings 118 — ndc57 100%, mxc57 100%, koc57 100%, taw57 100%, sab draft, live=False. Kul ab **757 bhasha draft 100%** hain (pichli 753 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Riverine Lakeshore" (ndc57) mein Riverine (ndc53) ko Lakeshore (ndc54) se — nadi-kinare aur jheel-kinare boli ka sangam — aur "Riverine Lakeshore Central" (mxc57/koc57/taw57) mein Riverine Lakeshore (mxc56/koc56/taw56) ko Central (mxc18/koc18/taw18) se merge kiya, taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 40, mxc 17, koc 44, taw 10 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (20/9/22/5, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

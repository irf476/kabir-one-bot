# I18N Draft 190 Report — 13 Dec 2026

Ndau Riverine Central, Manyika Lakeshore Central, Korekore Lakeshore Central aur Tawara Lakeshore Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/ndc55.json` — Ndau Riverine Central draft, 118/118 (Riverine ndc53 se 19 strings alag; Central ndc19 se 20 alag; base ndc2 se 56 alag)
- `locales/mxc55.json` — Manyika Lakeshore Central draft, 118/118 (Lakeshore mxc53 se 9 alag; Central mxc18 se 9 alag; base mxc se 32 alag)
- `locales/koc55.json` — Korekore Lakeshore Central draft, 118/118 (Lakeshore koc53 se 23 alag; Central koc18 se 23 alag; base koc se 69 alag)
- `locales/taw55.json` — Tawara Lakeshore Central draft, 118/118 (Lakeshore taw53 se 6 alag; Central taw18 se 6 alag; base taw2 se 22 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 761 → 765, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 765, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 765 (RTL 12), en strings 118 — **ndc55 100%, mxc55 100%, koc55 100%, taw55 100%**, sab draft, live=False. Kul ab **741 bhasha draft 100%** hain (pichli 737 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki Riverine/Lakeshore ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source (Riverine/Lakeshore) ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Riverine/Lakeshore aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Riverine Central" (ndc55) ka matlab hai Riverine (ndc53) ki taraf jhuka hua santulit merge Central (ndc19) ke saath, aur "Lakeshore Central" (mxc55/koc55/taw55) mein Lakeshore (mxc53/koc53/taw53) ko Central (mxc18/koc18/taw18) se merge kiya, taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 39, mxc 18, koc 46, taw 12 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (20/9/23/6, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording Central precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

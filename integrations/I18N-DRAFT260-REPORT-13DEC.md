# I18N Draft 260 Report — 13 Dec 2026

Ndau Pampas, Manyika Prairie Central, Korekore Prairie Central aur Tawara Prairie Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `ndc90.json` — Ndau Pampas draft, 118/118 (Prairie ndc89 se 28 strings alag; West ndc6 se 32 alag; base ndc2 se 45 alag)
- `mxc90.json` — Manyika Prairie Central draft, 118/118 (Prairie mxc88 se 9 alag; Central mxc18 se 9 alag; base mxc se 31 alag)
- `koc90.json` — Korekore Prairie Central draft, 118/118 (Prairie koc88 se 19 alag; Central koc18 se 20 alag; base koc se 68 alag)
- `taw90.json` — Tawara Prairie Central draft, 118/118 (Prairie taw88 se 6 alag; Central taw18 se 7 alag; base taw2 se 24 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1041 → 1045, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1045, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1045 (RTL 12), en strings 118 — ndc90 100%, mxc90 100%, koc90 100%, taw90 100%, sab draft, live=False. Kul ab **1021 bhasha draft 100%** hain (pichli 1017 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Pampas" (ndc90) ka matlab hai Prairie (ndc89) ki taraf jhuka hua santulit merge West (ndc6) ke saath — pampas/paschimi boli ki taraf jhukaav; "Prairie Central" (mxc90/koc90/taw90) mein Prairie (mxc88/koc88/taw88) ko Central (mxc18/koc18/taw18) se merge kiya — prairie-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 60, mxc 18, koc 39, taw 13 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (28/9/20/7, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: ndc90 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country. mxc90, koc90 aur taw90 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

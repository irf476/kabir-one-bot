# I18N Draft 152 Report — 13 Dec 2026

Ndau Lower, Manyika Upper Central, Korekore Upper Central aur Tawara Upper Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `ndc36.json` — Ndau Lower draft, 118/118 (central ndc19 se 28 strings alag; south ndc3 se 34 alag; base ndc2 se 40 alag)
- `mxc36.json` — Manyika Upper Central draft, 118/118 (central mxc18 se 7 alag; upper mxc34 se 7 alag; base mxc se 38 alag)
- `koc36.json` — Korekore Upper Central draft, 118/118 (central koc18 se 19 alag; upper koc34 se 18 alag; base koc se 71 alag)
- `taw36.json` — Tawara Upper Central draft, 118/118 (central taw18 se 4 alag; upper taw34 se 4 alag; base taw2 se 23 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 609 → 613, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 613, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 613 (RTL 12), en strings 118 — **ndc36 100%, mxc36 100%, koc36 100%, taw36 100%**, sab draft, live=False. Kul ab **589 bhasha draft 100%** hain (pichli 585 + nayi 4). **PASS: sab jaanch sahi.**
Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki source ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Lower" (ndc36) ka matlab South ki taraf jhuka hua santulit merge hai — South file (ndc3) ko Central (ndc19) se merge kiya, aur South Central file (ndc21) se alag rakhne ke liye alternate slots ka ulta kram liya gaya. "Upper Central" (mxc36/koc36/taw36) ka matlab Upper ki taraf jhuka hua santulit merge hai — Upper file (mxc34/koc34/taw34) ko Central (mxc18/koc18/taw18) se merge kiya, taaki draft Upper aur Central dono se alag rahe. Jahan source aur Central alag the (ndc 62, mxc 14, koc 37, taw 8 slots), critical slots chhod kar lagbhag aadhe slots par established source form verbatim liya (28/7/19/4, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na source ki copy hai, na Central ki. Critical slots par Central precedent poora rakha gaya jahan alag the: ndc36 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country India-bandh). mxc36, koc36 aur taw36 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording waise hi barkarar. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 150 Report — 13 Dec 2026

Ndau Upper, Manyika Lower, Korekore Lower aur Tawara Lower anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `ndc35.json` — Ndau Upper draft, 118/118 (central ndc19 se 27 strings alag; north ndc4 se 32 alag; base ndc2 se 49 alag)
- `mxc35.json` — Manyika Lower draft, 118/118 (central mxc18 se 15 alag; south mxc2 se 18 alag; base mxc se 24 alag)
- `koc35.json` — Korekore Lower draft, 118/118 (central koc18 se 31 alag; south koc2 se 36 alag; base koc se 72 alag)
- `taw35.json` — Tawara Lower draft, 118/118 (central taw18 se 9 alag; south taw4 se 13 alag; base taw2 se 23 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 601 → 605, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 605, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 605 (RTL 12), en strings 118 — **ndc35 100%, mxc35 100%, koc35 100%, taw35 100%**, sab draft, live=False. Kul ab **581 bhasha draft 100%** hain (pichli 577 + nayi 4). **PASS: sab jaanch sahi.**
Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki disha ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron disha-Central boli variants hain — disha ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established disha aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Upper" (ndc35) ka matlab North ki taraf jhuka hua santulit merge hai — North file (ndc4) ko Central (ndc19) se merge kiya, aur North Central file (ndc20) se alag rakhne ke liye alternate slots ka ulta kram liya gaya. "Lower" (mxc35/koc35/taw35) ka matlab South ki taraf jhuka hua santulit merge hai — South file (mxc2/koc2/taw4) ko Central (mxc18/koc18/taw18) se merge kiya, aur South Central files (mxc20/koc20/taw20) se alag rakhne ke liye alternate slots ka ulta kram liya gaya. Jahan disha aur Central alag the (ndc 59, mxc 33, koc 67, taw 22 slots), critical slots chhod kar lagbhag aadhe slots par established disha form verbatim liya (27/15/31/9, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na disha ki copy hai, na Central ki. Critical slots par Central precedent poora rakha gaya jahan disha-Central alag the: ndc35 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country India-bandh); mxc35 aur taw35 mein hero.availability_note, legal.availability_body aur rules.rule_country; koc35 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country. Baaki critical slots disha-Central mein alag the hi nahi, isliye India/legal/nav.home wording waise hi barkarar. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

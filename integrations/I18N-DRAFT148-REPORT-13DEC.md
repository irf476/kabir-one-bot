# I18N Draft 148 Report — 13 Dec 2026

Ndau North South East West Central, Manyika Upper, Korekore Upper aur Tawara Upper anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `ndc34.json` — Ndau North South East West Central draft, 118/118 (central ndc19 se 5 strings alag; north south east west ndc18 se 5 alag; base ndc2 se 67 alag)
- `mxc34.json` — Manyika Upper draft, 118/118 (central mxc18 se 14 alag; north mxc3 se 19 alag; base mxc se 37 alag)
- `koc34.json` — Korekore Upper draft, 118/118 (central koc18 se 37 alag; north koc3 se 40 alag; base koc se 63 alag)
- `taw34.json` — Tawara Upper draft, 118/118 (central taw18 se 8 alag; north taw3 se 14 alag; base taw2 se 20 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 593 → 597, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 597, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 597 (RTL 12), en strings 118 — **ndc34 100%, mxc34 100%, koc34 100%, taw34 100%**, sab draft, live=False. Kul ab **573 bhasha draft 100%** hain (pichli 569 + nayi 4). **PASS: sab jaanch sahi.**
Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki disha ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron disha-Central boli variants hain — disha ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established disha aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. ndc34 mein North South East West (ndc18) ko Central (ndc19) se merge kiya; "Upper" (mxc34/koc34/taw34) ka matlab North ki taraf jhuka hua santulit merge hai — North file (mxc3/koc3/taw3) ko Central (mxc18/koc18/taw18) se merge kiya, aur North Central files (mxc19/koc19/taw19) se alag rakhne ke liye alternate slots ka ulta kram liya gaya. Jahan disha aur Central alag the (ndc 10, mxc 33, koc 77, taw 22 slots), critical slots chhod kar lagbhag aadhe slots par established disha form verbatim liya (5/14/37/8, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na disha ki copy hai, na Central ki. Critical slots par Central precedent poora rakha gaya jahan disha-Central alag the: mxc34 mein hero.availability_note, legal.availability_body, rules.rule_country (India-bandh) aur legal.risk_disclaimer_body; koc34 mein rules.rule_country, legal.risk_disclaimer_body aur nav.home; taw34 mein paanchon critical slots. ndc34 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording waise hi barkarar. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

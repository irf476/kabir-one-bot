# I18N Draft 149 Report — 13 Dec 2026

Zezuru Upper, Karanga Upper, Kalanga Upper aur Nambya Upper anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `zez34.json` — Zezuru Upper draft, 118/118 (central zez18 se 21 strings alag; north zez3 se 26 alag; base zez se 32 alag)
- `kck66.json` — Karanga Upper draft, 118/118 (central kck34 se 4 alag; north kck4 se 5 alag; base kck se 12 alag)
- `kck67.json` — Kalanga Upper draft, 118/118 (central kck35 se 15 alag; north kck5 se 20 alag; base kck2 se 28 alag)
- `nmq33.json` — Nambya Upper draft, 118/118 (central nmq17 se 13 alag; north nmq3 se 16 alag; base nmq se 23 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 597 → 601, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 601, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 601 (RTL 12), en strings 118 — **zez34 100%, kck66 100%, kck67 100%, nmq33 100%**, sab draft, live=False. Kul ab **577 bhasha draft 100%** hain (pichli 573 + nayi 4). **PASS: sab jaanch sahi.**
Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki North ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron disha-Central boli variants hain — disha ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established disha aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Upper" ka matlab North ki taraf jhuka hua santulit merge hai — North file (zez3/kck4/kck5/nmq3) ko Central (zez18/kck34/kck35/nmq17) se merge kiya, aur North Central files (zez19/kck36/kck37/nmq18) se alag rakhne ke liye alternate slots ka ulta kram liya gaya. Jahan North aur Central alag the (zez 47, Karanga 9, Kalanga 35, nmq 29 slots), critical slots chhod kar lagbhag aadhe slots par established North form verbatim liya (21/4/15/13, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na North ki copy hai, na Central ki. Critical slots par Central precedent poora rakha gaya jahan North-Central alag the: zez34 mein paanchon (hero.availability_note, legal.availability_body, rules.rule_country India-bandh, legal.risk_disclaimer_body, nav.home); kck67 mein hero.availability_note, legal.availability_body, rules.rule_country aur nav.home; nmq33 mein legal.risk_disclaimer_body aur nav.home. kck66 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording waise hi barkarar. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

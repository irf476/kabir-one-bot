# I18N Draft 139 Report — 13 Dec 2026

Zezuru North East West Central, Karanga North East West Central, Kalanga North East West Central aur Nambya North East West Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `zez29.json` — Zezuru North East West Central draft, 118/118 (central zez18 se 17 strings alag; north east west zez13 se 22 alag; base zez se 46 alag)
- `kck56.json` — Karanga North East West Central draft, 118/118 (central kck34 se 4 alag; north east west kck24 se 3 alag; base kck se 13 alag)
- `kck57.json` — Kalanga North East West Central draft, 118/118 (central kck35 se 10 alag; north east west kck25 se 13 alag; base kck2 se 36 alag)
- `nmq28.json` — Nambya North East West Central draft, 118/118 (central nmq17 se 11 alag; north east west nmq12 se 11 alag; base nmq se 29 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 557 → 561, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 561, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 561 (RTL 12), en strings 118 — **zez29 100%, kck56 100%, kck57 100%, nmq28 100%**, sab draft, live=False. Kul ab **537 bhasha draft 100%** hain (pichli 533 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki North East West ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron North East West-Central boli variants hain — North East West ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established North East West aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. Jahan North East West aur Central alag the (zez 39, Karanga 7, Kalanga 23, nmq 22 slots), critical slots chhod kar lagbhag aadhe slots par established North East West form verbatim liya (17/4/10/11, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na North East West ki copy hai, na Central ki. Critical slots par Central precedent poora rakha gaya jahan alag the: zez29 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country India-bandh); kck57 mein hero.availability_note, legal.availability_body aur nav.home; nmq28 mein legal.risk_disclaimer_body. kck56 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording waise hi barkarar. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

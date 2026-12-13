# I18N Draft 135 Report — 13 Dec 2026

Zezuru North South Central, Karanga North South Central, Kalanga North South Central aur Nambya North South Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `i18n/locales/zez27.json` — Zezuru North South Central draft, 118/118 (central zez18 se 21 strings alag; north south zez11 se 21 alag; base zez se 48 alag)
- `i18n/locales/kck52.json` — Karanga North South Central draft, 118/118 (central kck34 se 4 alag; north south kck20 se 3 alag; base kck se 14 alag)
- `i18n/locales/kck53.json` — Kalanga North South Central draft, 118/118 (central kck35 se 13 alag; north south kck21 se 15 alag; base kck2 se 34 alag)
- `i18n/locales/nmq26.json` — Nambya North South Central draft, 118/118 (central nmq17 se 14 alag; north south nmq10 se 15 alag; base nmq se 32 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 541 → 545, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 545, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 545 (RTL 12), en strings 118 — **zez27 100%, kck52 100%, kck53 100%, nmq26 100%**, sab draft, live=False. Kul ab **521 bhasha draft 100%** hain (pichli 517 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki disha ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron North South-Central boli variants hain — North South ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established North South aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. Tareeka North Central / South Central / East Central / West Central / North East Central / North West Central / South East Central / South West Central aur mxc27/koc27/taw27 North South Central jaisa: jahan North South aur Central alag the (zez North South 42, Karanga North South 7, Kalanga North South 28, nmq North South 29 slots), critical slots chhod kar lagbhag aadhe slots par established North South form verbatim liya (21/4/13/14, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na North South ki copy hai, na Central ki. Critical slots par Central precedent poora rakha gaya jahan North South–Central alag the: zez27 mein legal.risk_disclaimer_body; kck53 mein hero.availability_note, legal.availability_body aur rules.rule_country (India-bandh); nmq26 mein legal.risk_disclaimer_body aur nav.home. kck52 mein koi critical slot North South–Central mein alag tha hi nahi, isliye India/legal/nav.home wording waise hi barkarar. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 121 Report — 13 Dec 2026

Zezuru South Central, Karanga South Central, Kalanga South Central aur Nambya South Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/zez20.json` — Zezuru South Central draft, 118/118 (central zez18 se 21 strings alag; south zez2 se 22 alag; base zez se 34 alag)
- `i18n/locales/kck38.json` — Karanga South Central draft, 118/118 (central kck34 se 5 alag; south kck3 se 5 alag; base kck se 9 alag)
- `i18n/locales/kck39.json` — Kalanga South Central draft, 118/118 (central kck35 se 15 alag; south kck7 se 18 alag; base kck2 se 29 alag)
- `i18n/locales/nmq19.json` — Nambya South Central draft, 118/118 (central nmq17 se 15 alag; south nmq2 se 16 alag; base nmq se 25 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 485 → 489, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 489, duplicate code 0

## Coverage (asal `check_i18n.py` chalaya, exit 0)
Bhasha kul 489 (RTL 12), en strings 118 — zez20 100%, kck38 100%, kck39 100%, nmq19 100%, sab draft, live=False. Kul ab **465 bhasha draft 100%** hain (pichli 461 + nayi 4). **PASS: sab jaanch sahi.**
Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki South ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron South Central boli variants hain — South ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established South aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. Tareeka mxc20/koc20/taw20 South Central jaisa: jahan South aur Central alag the (zez 43, kck Karanga 10, kck Kalanga 33, nmq 31 slots), critical slots chhod kar lagbhag aadhe slots par established South form verbatim liya (21/5/15/15, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na South ki copy hai, na Central ki. Critical slots par Central precedent poora rakha gaya jahan South-Central alag the: zez20 mein legal.risk_disclaimer_body; kck39 mein hero.availability_note, legal.availability_body, rules.rule_country (India-bandh) aur legal.risk_disclaimer_body; nmq19 mein legal.risk_disclaimer_body aur nav.home; kck38 mein koi critical slot South-Central mein alag tha hi nahi, isliye India/legal/nav.home wording waise hi barkarar. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

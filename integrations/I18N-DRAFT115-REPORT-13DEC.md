# I18N Draft 115 Report — 13 Dec 2026

Zezuru North South East West, Karanga North South East West, Kalanga North South East West aur Nambya North South East West anuvaad draft poora — chaaron 118/118 string, checker PASS. Koi deploy/LIVE nahi hua.

## Files

- `~/workspace/goals/kabir-one-bot/files/i18n/locales/zez17.json` — Zezuru North South East West draft, 118/118 (base zez se 71 strings alag)
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/kck32.json` — Karanga North South East West draft, 118/118 (base kck se 16 alag)
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/kck33.json` — Kalanga North South East West draft, 118/118 (base kck2 se 45 alag)
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/nmq16.json` — Nambya North South East West draft, 118/118 (base nmq se 43 alag)
- `~/workspace/goals/kabir-one-bot/files/i18n/languages.json` — chaaron nayi entry jodi (kul suchi 461 → 465, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 465, entries 465, duplicate code 0 (coordinator ne khud gin kar verify kiya)

## Coverage (coordinator ne asal `check_i18n.py` chalaya, exit 0)

- Bhasha kul 465 (RTL 12), en strings 118
- zez17 100%, kck32 100%, kck33 100%, nmq16 100% — sab draft, live=False
- Kul ab **441 bhasha draft 100%** hain (pichli 437 + nayi 4)
- **PASS: sab jaanch sahi**

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, `{currency}` placeholder aur brand naam "Kabir One Bot" aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli variants hain, kareebi base par pehle se established disha-variant forms ka sangam (merge) karke bane draft hain; jhootha native shabd kahin nahi ghada — zez17 mein 52 single-direction verbatim, 14 pair strings pairwise merges se verbatim, 5 triple (SEW) strings zez16 se verbatim, koi string chaaron dishaon mein nahi badli thi; ekmatra same-slot takraav 4 availability strings ke "now" slot par South `ikozvino` rakha, East `nyamusi` aur West `nhasi` nahi (zez9/zez6 precedent). kck32 mein North+East shared ona/taura/nzwisisa (10 strings), South `ruchiva`, East `cherechedza` (check slot par South vona par jeeta, kck16 precedent), East+West `cherechedza mahwi`, greeting mein North `sei` rakha (South seiko/East senyi/West drop nahi, kck20 precedent); kck26/kck24/kck30 se sirf 1-1 string alag — merge converge ho gaya. kck33 mein kck29 (North South West) par East ka `akhawunti` 13 strings mein joda; same-slot takraav precedent se North > East/West/South (shandula, nthu) aur South kanyi > West ng'umba. nmq16 mein 32 single-direction verbatim, 11 do/teen-disha strings established triple merges se verbatim; sirf 2 same-slot takraav purane faislon par — nav.home East `Musha` (West Ingumba nahi), legal disclaimer mein East `banhu kose` (South unhu wose nahi us slot mein). Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 99 Report — 13 Dec 2026

Zezuru South East, Karanga South East, Kalanga South East aur Nambya South East anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/zez9.json` — Zezuru South East draft, 118/118 (base zez se 49 strings alag)
- `i18n/locales/kck16.json` — Karanga South East draft, 118/118 (base kck se 16 strings alag)
- `i18n/locales/kck17.json` — Kalanga South East draft, 118/118 (base kck2 se 38 strings alag)
- `i18n/locales/nmq8.json` — Nambya South East draft, 118/118 (base nmq se 30 strings alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 397 → 401, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 401

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 401 (RTL 12), en strings 118 — zez9 100%, kck16 100%, kck17 100%, nmq8 100%, sab draft, live=False. Kul ab **377 bhasha draft 100%** hain (pichli 373 + nayi 4). PASS: sab jaanch sahi. Key parity: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match.

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli variants hain, kareebi base par South aur East dono ke pakke maloom boli-shabd/spelling badlav ka sangam (merge) karke bane draft hain; jhootha native shabd kahin nahi ghada — zez9 mein 10 overlap mein 6 par dono badlav jode, 4 availability strings par South `ikozvino` chuna (East `nyamusi` nahi); kck16 mein 4 strings par East `cherechedza` chuna (South `vona` nahi, taaki "see" ek hi eastern `ona` roop mein rahe), South se `ruchiva`/`seiko`, East se `ona/taura/nzwisisa`; kck17 mein 6 overlap strings par dono badlav jode, koi either/or chunav nahi; nmq8 mein 5 overlap mein 4 par dono badlav jode, sirf `legal.risk_disclaimer_body` par East `banhu kose` chuna (South `unhu wose` nahi). Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

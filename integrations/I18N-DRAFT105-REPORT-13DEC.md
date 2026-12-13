# I18N Draft 105 — 13 Dec 2026

Zezuru East West, Karanga East West, Kalanga East West aur Nambya East West anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/zez12.json` — Zezuru East West draft, 118/118 (base zez se 40 strings alag)
- `i18n/locales/kck22.json` — Karanga East West draft, 118/118 (base kck se 15 alag)
- `i18n/locales/kck23.json` — Kalanga East West draft, 118/118 (base kck2 se 37 alag)
- `i18n/locales/nmq11.json` — Nambya East West draft, 118/118 (base nmq se 18 alag)
- `i18n/languages.json` — chaaron nayi entry (kul suchi 421 → 425, RTL 12), status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 425

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 425 (RTL 12), en strings 118 — zez12 100%, kck22 100%, kck23 100%, nmq11 100%, sab draft, live=False. Kul ab **401 bhasha draft 100%** hain (pichli 397 + nayi 4). **PASS: sab jaanch sahi.** Key parity: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match.

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli variants hain, kareebi base par pehle se established East aur West variant forms ka sangam (merge) karke bane draft hain; jhootha native shabd kahin nahi ghada — zez12 mein 8 overlap mein 4 par alag shabdon ke badlav word-level jode aur 4 availability strings par East `nyamusi` chuna (West `nhasi` nahi); kck22 mein ekmatra overlap `errors.invalid_input` par East `cherechedza` + West `mahwi` jode, greeting se Manyika `senyi` hataya; kck23 mein 5 overlap mein 3 par dono badlav jode aur "answer" slot par East `handula` chuna (West `dabila` nahi, kck19 wala faisla); nmq11 mein ekmatra takraav `nav.home` par East `Musha` chuna (West `Ingumba` nahi, nmq9 wala faisla). Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 113 — 13 Dec 2026

Zezuru South East West, Karanga South East West, Kalanga South East West aur Nambya South East West anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/zez16.json` — Zezuru South East West draft, 118/118 (base zez se 61 strings alag)
- `i18n/locales/kck30.json` — Karanga South East West draft, 118/118 (base kck se 16 strings alag)
- `i18n/locales/kck31.json` — Kalanga South East West draft, 118/118 (base kck2 se 45 strings alag)
- `i18n/locales/nmq15.json` — Nambya South East West draft, 118/118 (base nmq se 36 strings alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 453 → 457, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 457

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 457 (RTL 12), en strings 118 — zez16 100%, kck30 100%, kck31 100%, nmq15 100%, sab draft, live=False. Kul ab **433 bhasha draft 100%** hain (pichli 429 + nayi 4). **PASS: sab jaanch sahi.** Key parity alag jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match.

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli variants hain, kareebi base par pehle se established South, East aur West variant forms ka sangam (merge) karke bane draft hain; jhootha native shabd kahin nahi ghada, North variant source ke roop mein istemal nahi hua — zez16 mein ek-disha verbatim 44 (South 21, East 11, West 12), do-disha pairwise verbatim 12 (zez9 se 5, zez6 se 4, zez12 se 3), teeno-disha 5 strings word-level jodi (hero.subheading mein South mitemo + East yenjodzi/njodzi + West rimwe nerimwe/kushanda; chaar availability strings ke ek hi "now" slot par South ikozvino rakha, East nyamusi aur West nhasi nahi — zez9/zez6 precedent); kck30 mein ek-disha verbatim 11 (South 1 ruchiva, East 10 ona/taura/nzwisisa, West akela 0), do-disha pairwise 4 (kck16 se 3 check-slot jahan East cherechedza rakha South vona nahi, kck10 se 1 greeting seiko), teeno-disha sirf errors.invalid_input (East cherechedza + West mahwi, South vona nahi); kck31 mein ek-disha verbatim 27 (South 8, East 12, West 7), South-East 6 kck17 se aur East-West 5 kck23 se verbatim, South-West pairwise file na hone se uski 7 strings yahin word-level jodi (mushango/neshango + ngwenu, milayo + shango + ngwenu; takraav par South nhu/nhu wose rakha West nnu/nnu wese nahi, nav.home South kanyi rakha West ng'umba nahi, jawab slot par East handula/n'handulo barkarar); nmq15 mein ek-disha verbatim 28 (South 18, East 4, West 6), South-East 5 nmq8 se verbatim (legal.risk_disclaimer_body ke "every person" slot par East banhu kose rakha South unhu wose nahi), East-West 1 nav.home nmq11 se (East Musha rakha West Ingumba nahi), South-West pairwise file na hone se uski 2 strings yahin word-level jodi (errors.invalid_input mein West ululamisa + South kakale; rules.disclaimer mein South zwake/zwakanyorwa + West ubhuze). Imaandaar sach ye bhi hai ki South-East-West wahi teen disha hain jo pehle South-West-East mein merge ho chuki hain, sirf kram alag hai, isliye chaaron ke merged strings apne South-West-East jodidaar se 0/118 alag nikle (zez16 = zez10, kck30 = kck18, kck31 = kck19, nmq15 = nmq9 strings mein) — copy nahi kiya, merge converge ho gaya, sirf `_meta` alag hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

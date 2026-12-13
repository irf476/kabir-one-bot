# I18N Draft 116 Report — 13 Dec 2026

Ndau North South East West, Manyika Central, Korekore Central aur Tawara Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/ndc18.json` — Ndau North South East West draft, 118/118 (base ndc2 se 72 strings alag; sabse kareebi triple ndc14 se 19 alag)
- `i18n/locales/mxc18.json` — Manyika Central draft, 118/118 (base mxc se 38 alag; mxc17 se 14 alag)
- `i18n/locales/koc18.json` — Korekore Central draft, 118/118 (base koc se 79 alag; koc17 se 37 alag)
- `i18n/locales/taw18.json` — Tawara Central draft, 118/118 (base taw2 se 26 alag; taw17 se 9 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 465 → 469, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 469, duplicate code 0

## Coverage (asal check_i18n.py chalaya, exit 0)
Bhasha kul 469 (RTL 12), en strings 118 — ndc18 100%, mxc18 100%, koc18 100%, taw18 100%, sab draft, live=False. Kul ab **445 bhasha draft 100%** hain (pichli 441 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match.

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli variants hain, kareebi base par pehle se established disha-variant forms ka sangam (merge) karke bane draft hain; jhootha native shabd kahin nahi ghada — ndc18 mein ek-disha 22 verbatim, do-disha 29 pairwise aur teen-disha 15 triple merges se, chaaron-disha 6 strings word-level jodi, speak par West taura/utaure aur help par North rubatsiro precedent barkarar, teen alag merge raaston se 118/118 ek jaise nikle; mxc18 Central santulit merge hai — saajha forms (senyi, kubwa, watengi) poore, North -ngo- aadhe slots mein, West mubatsiri/rubatsiro/onai/tiudzei, nyamusi sirf teeno India clauses mein, har string maujooda Manyika file mein attested; koc18 Central har key par family consensus form hai, tie par koc17, santulan ke liye West/North forms eased/badhaye, East rubetsero/kuzoserwa/zvino precedent barkarar; taw18 Central mein precedent barkarar (nav.home South kumba, now/continue West ikozvino/enderera mberi, create-account East zarura, greeting chaaron abhivaadan), 8 slots base taw2 par rakhe taaki koi disha haavi na ho, har badli string maujooda Tawara file se verbatim. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

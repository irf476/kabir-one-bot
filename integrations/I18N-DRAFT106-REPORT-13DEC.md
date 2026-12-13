# I18N Draft 106 — 13 Dec 2026

Ndau East West, Manyika North East West, Korekore North East West aur Tawara North East West anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/ndc13.json` — Ndau East West draft, 118/118 (base ndc2 se 66 strings alag)
- `i18n/locales/mxc13.json` — Manyika North East West draft, 118/118 (base mxc se 47 alag)
- `i18n/locales/koc13.json` — Korekore North East West draft, 118/118 (base koc se 77 alag)
- `i18n/locales/taw13.json` — Tawara North East West draft, 118/118 (base taw2 se 27 alag)
- `i18n/languages.json` — chaaron nayi entry (kul suchi 425 → 429, RTL 12), status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 429

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 429 (RTL 12), en strings 118 — ndc13 100%, mxc13 100%, koc13 100%, taw13 100%, sab draft, live=False. Kul ab **405 bhasha draft 100%** hain (pichli 401 + nayi 4). **PASS: sab jaanch sahi.** Key parity alag jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match.

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli variants hain, kareebi base par pehle se established disha-variant forms ka sangam (merge) karke bane draft hain; jhootha native shabd kahin nahi ghada — ndc13 mein East (ndc5: ch→c spelling, mare, besero, shangu) + West (ndc6: chete, taura, kumba, zvakare, kunyangwe, negative ha-), 32 overlap strings par alag shabdon ke badlav word-level jode, ekmatra same-slot takraav "speak" par West `taura/utaure` chuna (East `vereketa` nahi, ndc11 precedent), aur East c-spelling West shabdon par bhi lagi (`cete`, `haicawaniki`); mxc13 mein North (-ngo-, kubwa, watengi) + East (senyi) + West (mubatsiri/rubatsiro, onai, tiudzei), greeting mein West `Ndiudzei, ndingakubatsirai` + East `senyi` jode, takraav par East `senyi`, North/East `kubwa/watengi`, North `-ngo-` aur West help/see/tell forms chune; koc13 mein koc12 (EastWest) par North joda, help/refund/now par East form (`rubetsero`, `zosera/kuzoserwa`, `zvino` — koc10/koc12 precedent), North `gadzira akaunti` chuna (West `vaka` nahi, koc8 precedent); taw13 mein taw12 (EastWest) par North joda, greeting mein teeno abhivaadan jode ("Mhoroi, mwakadii, kwaziwai!"), now/continue par West form (`ikozvino`, `enderera mberi` — taw10/taw12 precedent), `zarura`/`rurimi` East chune (taw7 precedent). Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

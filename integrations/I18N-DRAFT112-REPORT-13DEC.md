# I18N Draft 112 — 13 Dec 2026

Ndau North South West, Manyika South East West, Korekore South East West aur Tawara South East West anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/ndc16.json` — Ndau North South West draft, 118/118 (base ndc2 se 59 strings alag)
- `i18n/locales/mxc16.json` — Manyika South East West draft, 118/118 (base mxc se 27 alag)
- `i18n/locales/koc16.json` — Korekore South East West draft, 118/118 (base koc se 88 alag)
- `i18n/locales/taw16.json` — Tawara South East West draft, 118/118 (base taw2 se 31 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 449 → 453, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 453

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 453 (RTL 12), en strings 118 — ndc16 100%, mxc16 100%, koc16 100%, taw16 100%, sab draft, live=False. Kul ab **429 bhasha draft 100%** hain (pichli 425 + nayi 4). **PASS: sab jaanch sahi.** Key parity alag jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match.

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli variants hain, kareebi base par pehle se established disha-variant forms ka sangam (merge) karke bane draft hain; jhootha native shabd kahin nahi ghada — ndc16 mein ek-disha verbatim 34 (North 12, South 5, West 17), do-disha pairwise verbatim 18 (ndc12 se 2, ndc9 se 11, ndc10 se 5), teeno-disha 7 strings word-level jodi, koi same-slot takraav nahi mila (payment.confirmation_note mein chete + ngesure kwokuongororwa + nehurongwa + hausimbisi; rules.disclaimer mein utaure + nerubatsiro + metsa), East (ndc5) signature forms import nahi hue; mxc16 mein South+East (mxc9) par West joda — 23 ek-disha, 3 do-disha pairwise, 1 teeno-disha (robot.greeting "Ndiudzei, ndingakubatsirai senyi?", senyi rakha sei nahi, mxc6/mxc12 precedent), North (mxc3) ke -ngo- forms 0, aur imaandaar sach ye hai ki mxc10 (South West East, wahi teen disha alag kram) se strings mein 0/118 alag nikli — copy nahi kiya, merge converge ho gaya, sirf _meta alag hai; koc16 mein South+East (koc9) par West joda — ek-disha 41, do-disha pairwise 39, teeno-disha 8 word-level, refund slot par East jeeta (kuzosera/kuzoserwa, EW precedent), rules.rule_no_withdrawal mein West jeeta, North (koc3) signature forms import nahi hue, koc10 se sirf 3 strings alag (auth.create_account, errors.invalid_input, robot.language_note); taw16 mein South+East (taw9) par West joda — ek-disha 21, do-disha pairwise 9, teeno-disha sirf robot.greeting (South-East-West kram), nav.home South kumba > East kumusha, chaar "now" strings mein West ikozvino > East zvino, pricing.buy_button West enderera mberi > East pfuurira, North (taw3) signature forms 0, taw10 se sirf 1 string (greeting kram) alag. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

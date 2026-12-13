# I18N Draft 90 Report — 13 Dec 2026

Ndau East, Manyika West, Korekore West aur Tawara East anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/ndc5.json` — Ndau East (chiNdau East) draft, 118/118
- `i18n/locales/mxc5.json` — Manyika West (chiManyika West) draft, 118/118
- `i18n/locales/koc5.json` — Korekore West (chiKorekore West) draft, 118/118
- `i18n/locales/taw5.json` — Tawara East (chiTawara East) draft, 118/118
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 361 → 365, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 365

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 365 (RTL 12), en strings 118 — ndc5 100%, mxc5 100%, koc5 100%, taw5 100%, sab draft, live=False. Kul ab **341 bhasha draft 100%** hain (pichli 337 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, 4/7/15/25 ankde rules mein maujood.

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli variants hain, kareebi base par sirf pakke maloom boli-shabd/spelling badal kar bane draft hain — ndc5 base ndc2 se 58/118 alag (Mozambique-side Cindau spelling ch→c, mari→mare, rubetso→besero, reketa→vereketa, mitero→shangu; ndc3 dakshini aur ndc4 uttari forms nahi dohraye), mxc5 base mxc se 13/118 alag (mubetseri→mubatsiri, rubetsero→rubatsiro, tirevai→tiudzei, vonai→onai; mxc2/mxc3/mxc4 ke senyi/nyamusi/wa-/kubwa/-ngo- forms nahi liye), koc5 base koc se 50/118 alag (kuzvibata, mitemo/mutemo, rubatsiro, choga, chinangwa, kukara, cherekedza, dzoserwa, panguva ino, -mbofa never-forms; Tonga shabd pakke saboot bina nahi daale, koc2/koc3/koc4 ke khaas forms nahi dohraye), taw5 base taw2 se 18/118 alag (mwakadii/ndapota/sei greeting, kumusha, zarura, pfuurira, nekukasika, zvekare, rubatsiro, rurimi, unokwanisa, zvino; taw3/taw4 ke khaas forms nahi dohraye). Jhootha native shabd kahin nahi ghada; har file ke `_meta.note` mein native review ki shart saaf hai. Native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

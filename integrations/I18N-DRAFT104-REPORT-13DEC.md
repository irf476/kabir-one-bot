# I18N Draft 104 Report — 13 Dec 2026

Ndau North South, Manyika East West, Korekore East West aur Tawara East West anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/ndc12.json` — Ndau North South draft, 118/118 (base ndc2 se 42 strings alag)
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/mxc12.json` — Manyika East West draft, 118/118 (base mxc se 19 strings alag)
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/koc12.json` — Korekore East West draft, 118/118 (base koc se 61 strings alag)
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/taw12.json` — Tawara East West draft, 118/118 (base taw2 se 23 strings alag)
- `~/workspace/goals/kabir-one-bot/files/i18n/languages.json` — chaaron nayi entry jodi (kul suchi 417 → 421, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 421

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 421 (RTL 12), en strings 118 — ndc12 100%, mxc12 100%, koc12 100%, taw12 100%, sab draft, live=False. Kul ab **397 bhasha draft 100%** hain (pichli 393 + nayi 4). **PASS: sab jaanch sahi.**
Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match.

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli variants hain, kareebi base par pehle se established disha-variant forms ka sangam (merge) karke bane draft hain; jhootha native shabd kahin nahi ghada.
- ndc12: North (ndc4, 32 strings: nge-→ne-, -betser-→-batsir- rubatsiro) + South (ndc3, 19 strings: -eshe, ngesure, metsa, kubvira, hlala, kudai nge-, Tinyorere tsamba, isusu). 9 overlap strings mein dono badlav alag shabdon par the, word-level jod diye (kudai nemutemo, ngesure … nehurongwa, nerubatsiro + metsa, nemari + yeshe); koi same-slot takraav chunna nahi pada.
- mxc12: East (mxc4, 7 strings: kubwa, senyi, watengi) + West (mxc5, 13 strings: mubatsiri, rubatsiro, kubatsira, tiudzei, onai, anoonekwa). Ekmatra overlap robot.greeting mein dono jod diye: "Ndiudzei, ndingakubatsirai senyi?"
- koc12: East (koc4, 31 strings: betsera/rubetsero/mubetseri, reva, vona, zima/yakazima, zosera/kuzoserwa, zvino, kuwanikwa, dzese, watengi, senyi) + West (koc5, 50 strings: kuzvibata, mitemo/mutemo, choga, chinangwa, kukara, cherekedza, vaka akaunti, -mbofa forms). 20 overlap mein alag shabdon ke badlav jode (mubetseri+kuzvibata+choga, choga+yakazima, vona+chinangwa+zima, cherekedza kuwanikwa, Mutemo wekuzosera); ek hi slot ke takraav par East form chuna (rubetsero, kuzoserwa, zvino — koc10 wala faisla), isliye un slots par West rubatsiro/dzoserwa/panguva ino nahi aaye.
- taw12: East (taw5, 18 strings: mwakadii, ndapota, sei, kumusha, zarura, nekukasika, zvekare, rubatsiro, rurimi, unokwanisa) + West (taw6, 12 strings: kwaziwai, ikozvino, tarisa/tariswa, ona, apa, enderera mberi). 7 overlap mein greeting dono jode ("Mwakadii, kwaziwai! … Ndapota mundiudze, ndingakubatsirai sei?") aur invalid_input mein tarisa + zvekare jode; ek hi slot ke takraav par West form chuna (ikozvino, zvino nahi; enderera mberi, pfuurira nahi — taw10 wala faisla).
Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

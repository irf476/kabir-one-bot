# I18N Draft 100 Report — 13 Dec 2026

Ndau South West, Manyika South West East, Korekore South West East aur Tawara South West East anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/ndc10.json` — Ndau South West draft, 118/118 (base ndc2 se 47 strings alag)
- `i18n/locales/mxc10.json` — Manyika South West East draft, 118/118 (base mxc se 27 strings alag)
- `i18n/locales/koc10.json` — Korekore South West East draft, 118/118 (base koc se 87 strings alag)
- `i18n/locales/taw10.json` — Tawara South West East draft, 118/118 (base taw2 se 31 strings alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 401 → 405, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 405

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 405 (RTL 12), en strings 118 — ndc10 100%, mxc10 100%, koc10 100%, taw10 100%, sab draft, live=False. Kul ab **381 bhasha draft 100%** hain (pichli 377 + nayi 4). PASS: sab jaanch sahi. Key parity alag jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match.

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli variants hain, kareebi base par pehle se established disha-variant forms ka sangam (merge) karke bane draft hain; jhootha native shabd kahin nahi ghada — ndc10 mein South (ndc3: -eshe, metsa, kubvira, hlala, kudai nge-, ngesure, isusu) + West (ndc6: chete, taura, kumba, zvakare, kunyangwe, negative ha-) ke badlav alag-alag shabdon par the, isliye 12 overlap strings par dono jod diye, koi same-slot takraav nahi mila; mxc10 mein South West (mxc6: senyi, nyamusi, watengi, revai, mubatsiri, rubatsiro, tiudzei, onai) + East (mxc4: kubwa, senyi, watengi) — 3 overlap mein senyi/watengi ek jaise the aur `legal.availability_body` par kubwa + nyamusi dono jode, -ngo- form nahi laaya gaya; koc10 mein South West (koc6: ngozi, nhanho, pazana, mhindu, kuzvibata, mitemo, choga, chinangwa, cherekedza, -mbofa) + East (koc4: betsera/rubetsero, reva/tirevai, zima/yakazima, zosera/kuzoserwa, zvino, dzese, watengi, senyi) — 12 strings par word-level combine, ek hi slot ke takraav par East form chuna (rubetsero > rubatsiro, zosera/kuzoserwa > dzoserwa/kudzoserwa, zvino > panguva ino, dzese > zvese, yakazima > yadzimwa; `payment.disclaimer` ka hakudzoserwi koc6 se hu-ba-hu rakha kyunki koc4 ne woh string badli hi nahi thi); taw10 mein Tawara ki South West file na hone se South (taw4: mhoro, taura, kumba, chidiki, -ese) + West (taw6: kwaziwai, ikozvino, tarisa, ona, apa, enderera mberi) + East (taw5: mwakadii, ndapota, sei, zarura, pfuurira, rubatsiro, rurimi, unokwanisa, zvino) ka triple merge hai — greeting mein teeno abhivaadan jode, nav.home par South kumba chuna (East kumusha nahi, taw9 jaisa), pricing button par West enderera mberi chuna (East pfuurira nahi), parizvino wali 4 strings par West ikozvino chuna (East zvino nahi), baaki overlap par alag-shabd badlav jod diye. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

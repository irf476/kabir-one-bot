# I18N Draft 108 — 13 Dec 2026

Ndau North East West, Manyika North South East, Korekore North South East aur Tawara North South East anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/ndc14.json` — Ndau North East West draft, 118/118 (base ndc2 se 70 strings alag)
- `i18n/locales/mxc14.json` — Manyika North South East draft, 118/118 (base mxc se 47 alag)
- `i18n/locales/koc14.json` — Korekore North South East draft, 118/118 (base koc se 94 alag)
- `i18n/locales/taw14.json` — Tawara North South East draft, 118/118 (base taw2 se 29 alag)
- `i18n/languages.json` — chaaron nayi entry (kul suchi 433 → 437, RTL 12), status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 437

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 437 (RTL 12), en strings 118 — ndc14 100%, mxc14 100%, koc14 100%, taw14 100%, sab draft, live=False. Kul ab **413 bhasha draft 100%** hain (pichli 409 + nayi 4). **PASS: sab jaanch sahi.** Key parity alag jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match.

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli variants hain, kareebi base par pehle se established disha-variant forms ka sangam (merge) karke bane draft hain; jhootha native shabd kahin nahi ghada — ndc14 mein ndc13 (East West) par North (ndc4: nge-→ne-, -betser-→-batsir-, ere→here) joda, East ke c-spelling/mare/shangu aur West ke cete/taura/kumba/zvakare/ha- barkarar, help takraav par ndc8 precedent se northern `rubatsiro` rakha (eastern besero nahi) aur speak par ndc13 precedent se western `taura/utaure` rakha (eastern vereketa nahi); mxc14 mein mxc11 (North South) par East (mxc4) joda — East ki kubwa/watengi strings mxc11 mein pehle se maujood theen, asal East jod sirf greeting raha aur senyi/sei takraav mein mxc7/mxc13 precedent (East maujood ⇒ greeting senyi) se greeting "Ndirevai, ndingakubetserai senyi?" rakha, ab senyi chaaron jagah hai aur North sei kahin nahi bacha, baaki mxc11 distributions (nyamusi teenon India clauses mein, zvino errors mein; revai footer/robot mein, taurai rules mein) barkarar; koc14 mein koc11 (North South) par East (koc4) joda, har combined string hu-ba-hu koc7 (North+East) ya koc9 (South+East) se li, word-level combine (mubetseri+yeexchange, Tirevai+munyika yako, yakazima+nguva ipi zvayo, chega chega+kuzosera), same-slot takraav par koc13 precedent se help/refund/now mein East form (`rubetsero`, `zosera/kuzoserwa` — footer mein South mutemo + East kuzoserwa, `zvino`), East vona/zima/yakazima North tarisa/dzima aur South yadzimwa par, baaki koc11 ka North-priority (njodzi/mirayiro/danho/muzana) aur South-only forms (ngozi/mirau/nhanho/mhindu/pazana/rega rega) apni jagah barkarar; taw14 mein taw11 (North South) par East (taw5) joda, greeting word-level join mhoroi (North) + mhoro (South) + mwakadii/ndapota (East) seiko ke saath (makadiiwo/sei nahi, taw7 precedent), language_note mein south taura + east rurimi (taw9) aur north mutauro wekunyumba support intro mein, rules disclaimer mein north tawura + east rubatsiro (taw7), create_account mein east zarura > north vhurai, nav.home mein south kumba > east kumusha (kumusha file mein nahi), West signature forms (kwaziwai, ikozvino, enderera mberi aadi) bilkul nahi aaye. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

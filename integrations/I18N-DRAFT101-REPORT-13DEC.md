# I18N Draft 101 Report — 13 Dec 2026

Zezuru South West East, Karanga South West East, Kalanga South West East aur Nambya South West East anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/zez10.json` — Zezuru South West East draft, 118/118 (base zez se 61 strings alag)
- `i18n/locales/kck18.json` — Karanga South West East draft, 118/118 (base kck se 16 strings alag)
- `i18n/locales/kck19.json` — Kalanga South West East draft, 118/118 (base kck2 se 45 strings alag)
- `i18n/locales/nmq9.json` — Nambya South West East draft, 118/118 (base nmq se 36 strings alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 405 → 409, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 409

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 409 (RTL 12), en strings 118 — zez10 100%, kck18 100%, kck19 100%, nmq9 100%, sab draft, live=False. Kul ab **385 bhasha draft 100%** hain (pichli 381 + nayi 4). PASS: sab jaanch sahi. Key parity alag jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match.

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli variants hain, kareebi base par pehle se established disha-variant forms ka sangam (merge) karke bane draft hain; jhootha native shabd kahin nahi ghada — zez10 mein South West (zez6: ndapota, -ose, rava, gashira, mitemo, apa, ikozvino, nyangwe, musha, rubatsiro, rimwe nerimwe, tarisa/tariswa, kushanda, mamiriro, yakamirira, chengetedza mari yako kutanga, tangira, enda mberi, mumaoko ako, ruchiva, meseji) + East (zez4: njodzi, yambiro, reva/ureve, mubetseri, mutauro, mashandiro ayo, wa-/watengi); 13 dono-badli strings mein 9 par alag shabdon ke badlav word-level jode, aur 4 availability strings (errors.country_not_available, hero.availability_note, legal.availability_body, rules.rule_country) par East nyamusi ki jagah South West ikozvino rakha (zez9 wala faisla; nyamusi file mein kahin nahi); kck18 mein South West (kck10: ruchiva tagline mein, seiko greeting mein, mahwi) + East (kck6: ona/anoonekwa/inoonekwa, taura, nzwisisa, cherechedza); 4 takraav strings (errors.invalid_input, how_it_works.step_1_title, how_it_works.step_4_title, payment.disclaimer) par East cherechedza rakha, South vona nahi (kck16 wala faisla, taaki 'see' ek hi eastern ona roop mein rahe), aur errors.invalid_input mein cherechedza + West mahwi dono jode ("Ndokumbira cherechedza mahwi awakaisa, woedza zvakare.") — ye ek string dono sources se alag hai; kck19 mein Kalanga South West file na hone se South (kck7: ngwenu, nhu/nhu wose, kanyi, ngeno, milayo) + West (kck11: shango, linga, leba, tjini, ikaale, mahhuba) + East (kck9: akhawunti, handula/n'handulo, bvuma, khetha, tjiphiri, yendila mbeli) ka triple merge hai — same-slot takraav par home = South kanyi (West ng'umba nahi), person = South nhu/nhu wose (West nnu nahi), answer = East handula/n'handulo (West dabila nahi), baaki badlav alag slots par jode gaye; nmq9 mein Nambya South West file na hone se South (nmq2: bona, mazhuba, yose/wose, unhu, kakale, zw- spelling) + West (nmq5: ipya, ngweno, lulamisa, ose, chishoma, chimwe, bhuza) + East (nmq4: musha, gole, mbvunzo, pindula, tobela, bala, banhu kose, tambula) ka triple merge hai — nav.home par East musha chuna (West ingumba nahi), legal 'every person' slot par East banhu kose chuna (South unhu wose us slot par nahi, unhu baaki jagah barkarar), footer.rights mein West ose chuna (base jose ki jagah), baaki overlap par alag-shabd badlav jod diye (jaise errors.invalid_input mein lulamisa + kakale, rules.disclaimer mein ubhuze + zw- spelling). Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

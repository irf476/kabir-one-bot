# I18N Draft 114 — 13 Dec 2026

Ndau South East West, Manyika North South East West, Korekore North South East West aur Tawara North South East West anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/ndc17.json` — Ndau South East West draft, 118/118 (base ndc2 se 68 strings alag)
- `i18n/locales/mxc17.json` — Manyika North South East West draft, 118/118 (base mxc se 52 strings alag)
- `i18n/locales/koc17.json` — Korekore North South East West draft, 118/118 (base koc se 95 strings alag)
- `i18n/locales/taw17.json` — Tawara North South East West draft, 118/118 (base taw2 se 34 strings alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 457 → 461, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 461

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 461 (RTL 12), en strings 118 — ndc17 100%, mxc17 100%, koc17 100%, taw17 100%, sab draft, live=False. Kul ab **437 bhasha draft 100%** hain (pichli 433 + nayi 4). **PASS: sab jaanch sahi.** Key parity alag jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match.

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli variants hain, kareebi base par pehle se established disha-variant forms ka sangam (merge) karke bane draft hain; jhootha native shabd kahin nahi ghada — ndc17 mein ek-disha 30 (South 2, East 21, West 7), do-disha 27 pairwise precedent se (ndc7 se 5, ndc10 se 1, ndc13 se 21), teeno-disha 11 word-level jodi; ekmatra same-slot takraav "speak" par West `taura/utaure` rakha East `vereketa` nahi (ndc11/ndc13 precedent), East ki c-spelling West shabdon par bhi (`cete`, `haicawaniki`), aur imaandaar sach ye hai ki South-East-West wahi teen disha hain jo ndc11 (South West East) mein hain, sirf kram alag hai, isliye merged strings ndc11 se 0/118 alag nikli — copy nahi kiya, merge converge ho gaya, sirf `_meta` alag hai; mxc17 mein koi string chaaron dishaon se nahi badli (zyada se zyada teen), mxc15 par East jodne se asal mein sirf ek shabd badla — greeting mein `senyi` (mxc13/mxc16 mein pehle se attested wahi string), isliye sabse kareebi triple mxc15 se sirf 1 string alag hai; `nyamusi` sirf teen India clauses mein aur `errors.country_not_available` mein `zvino` barkarar, `revai` footer/language-note mein aur `rules.disclaimer` mein `taurai`, composed forms `angoonekwa`/`ingoonekwa`/`angobwa` precedent jaise; koc17 mein 23 base jaisi, 28 ek-disha, 42 do-disha pairwise se, 22 teen-disha triple se aur sirf 3 chaar-disha strings word-level jodi, teeno roop pehle se koc13/koc16 mein attested hain; East ke help/refund/now roop (`rubetsero`, `kuzoserwa`, `zvino`) jeete, North `gadzira akaunti` jeeta, aur North+South strings mein North roop jabki South-only strings mein South roop barkarar — ye chaar-disha composite koi asal attested boli nahi hai, native review ko dono set ek-roop karne honge; taw17 mein 22 ek-disha, 9 do-disha, 2 teen-disha aur 1 chaar-disha string, greeting ke alawa har string base/disha/triple file se hu-ba-hu hai, greeting chaaron abhivaadanon se word-level jodi ("Mhoroi, mhoro, mwakadii, kwaziwai! … ndapota … seiko?"); `nav.home` South `kumba`, chaar "now" strings West `ikozvino`, `pricing.buy_button` West `enderera mberi`, `auth.create_account` East `zarura`, speak slot-wise bantaa, aur sabse kareebi triple taw16 se sirf 6 strings alag hain. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 109 — 13 Dec 2026

Zezuru North South East, Karanga North South East, Kalanga North South East aur Nambya North South East anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/zez14.json` — Zezuru North South East draft, 118/118 (base zez se 60 strings alag)
- `i18n/locales/kck26.json` — Karanga North South East draft, 118/118 (base kck se 16 alag)
- `i18n/locales/kck27.json` — Kalanga North South East draft, 118/118 (base kck2 se 38 alag)
- `i18n/locales/nmq13.json` — Nambya North South East draft, 118/118 (base nmq se 37 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 437 → 441, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 441

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 441 (RTL 12), en strings 118 — zez14 100%, kck26 100%, kck27 100%, nmq13 100%, sab draft, live=False. Kul ab **417 bhasha draft 100%** hain (pichli 413 + nayi 4). **PASS: sab jaanch sahi.** Key parity alag jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match.

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli variants hain, kareebi base par pehle se established disha-variant forms ka sangam (merge) karke bane draft hain; jhootha native shabd kahin nahi ghada — zez14 mein zez11 (North South) par East (zez4) joda, North∩East overlap 0 raha isliye North-vs-East takraav hua hi nahi, aur zez11∩zez4 ke 10 overlap bilkul zez9 (South East) wale hain jinka zez9 result verbatim rakha: 6 strings mein South+East ke alag-shabd badlav word-level jode (njodzi/yambiro ke saath ndapota/mitemo/-ose aadi) aur 4 availability strings mein ek hi slot par South `ikozvino` ko East `nyamusi` par jeet di gayi (zez9 faisla), isliye nyamusi strings mein kahin nahi aata, West signature forms bhi nahi ghuse; kck26 mein kck20 (North South) par East (kck6) joda — East ke ona/taura/nzwisisa 10 strings mein kck20 mein pehle se identical the, 4 check-slot par South vona vs East cherechedza mein kck16 precedent se East `cherechedza` rakha, greeting mein East senyi vs North sei mein kck12 precedent se `sei` rakha (seiko bhi nahi), brand.tagline mein South ruchiva barkarar, Kalanga forms aur West mahwi bilkul nahi; kck27 mein kck21 (North South) par East (kck9) joda — East se sirf `akhawunti` spelling 13 strings mein li (2 jagah South ke saath word-level jod, kck17 precedent), baaki 10 East strings North se ek hi slot par takraati thi isliye kck13 precedent se North forms rakhe (shandula/shandulo over handula/n'handulo, dumila/duma over bvuma, shala over khetha, iphiri over tjiphiri, dwilila mbeli over yendila mbeli) aur person mein nthu over nhu barkarar, West signature forms aur Karanga import bilkul nahi; nmq13 mein nmq10 (North South) par East (nmq4) joda — East forms (musha, gole, mbvunzo, pindula, tobela, bala/ubale/Ndabala, banhu kose, tambula) North (mawhi, tengisa) + South (bona, mazhuba, yose/wose, unhu, kakale, zw-) ke saath word-level jode, ek asal takraav legal.risk_disclaimer_body mein South unhu wose vs East banhu kose par nmq8 precedent se East `banhu kose` chuna (unhu auth.otp_note mein ab bhi hai), nav.home = `Musha`, core Nambya forms (lulimi, imali, lebeleka, ngweno, ndapota, koga, jose) barkarar, West signature forms aur Kalanga import bilkul nahi. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

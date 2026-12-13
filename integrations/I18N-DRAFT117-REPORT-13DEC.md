# I18N Draft 117 Report — 13 Dec 2026

Zezuru Central, Karanga Central, Kalanga Central aur Nambya Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/zez18.json` — Zezuru Central draft, 118/118 (base zez se 47 strings alag; zez17 North South East West se 24 alag)
- `i18n/locales/kck34.json` — Karanga Central draft, 118/118 (base kck se 12 alag; kck32 se 6 alag)
- `i18n/locales/kck35.json` — Kalanga Central draft, 118/118 (base kck2 se 38 alag; kck33 se 16 alag)
- `i18n/locales/nmq17.json` — Nambya Central draft, 118/118 (base nmq se 28 alag; nmq16 se 15 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 469 → 473, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 473, duplicate code 0

## Coverage (asal check_i18n.py chalaya, exit 0)
Bhasha kul 473 (RTL 12), en strings 118 — zez18 100%, kck34 100%, kck35 100%, nmq17 100%, sab draft, live=False. Kul ab **449 bhasha draft 100%** hain (pichli 445 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki kisi purani file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron Central boli variants hain — balanced middle merge, paanchvi attested boli NAHI; kareebi base par pehle se established disha-variant forms ka santulit sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. zez18 mein shared/multi-direction 19 strings zez17 jaisi (availability mein South ikozvino, East nyamusi/West nhasi nahi), single-direction 52 mein se 28 rakhi (North 5/10, South 10/20, East 6/11, West 7/11) aur 24 slots base par wapas; duplicate slots baante (nav.support Rubatsiro / support.heading Rutsigiro). kck34 mein North+East shared ona/taura/nzwisisa 10 mein se 6 strings mein, 4 slots base par wapas (Vona/zwisisa/inovonekwa/Reva), check slots South vona 2 / East cherechedza 2 baante, South ruchiva sirf brand.tagline mein, West mahwi sirf errors.invalid_input mein, greeting North sei; Kalanga form koi import nahi. kck35 mein kck33 ke North-wins precedent se jaan-boojh kar santulan ke liye hata: jawab slot East handula / West dabila / North shandula baanta, accept slot East bvuma / North duma, person slot South nhu / North nthu wose, aur akaunti/mirau jaise dohraaye forms kuch slots par base par wapas; ek-slot seema (kanyi/dwilila mbeli/iphiri/shala) note mein saaf likhi; Karanga form koi import nahi. nmq17 mein shared 11 strings nmq16 jaisi, single-direction South 6/15, North 3/7, East 3/4, West 5/6 rakhe aur 15 slots base par wapas; precedent pakka — nav.home East Musha (West Ingumba nahi), legal disclaimer mein East banhu kose (South unhu wose us slot mein nahi, unhu auth.otp_note mein; wose string mein nahi rakha, ye caveat note mein saaf hai). Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 111 — 13 Dec 2026

Zezuru North South West, Karanga North South West, Kalanga North South West aur Nambya North South West anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/zez15.json` — Zezuru North South West draft, 118/118 (base zez se 60 strings alag)
- `i18n/locales/kck28.json` — Karanga North South West draft, 118/118 (base kck se 16 alag)
- `i18n/locales/kck29.json` — Kalanga North South West draft, 118/118 (base kck2 se 34 alag)
- `i18n/locales/nmq14.json` — Nambya North South West draft, 118/118 (base nmq se 39 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 445 → 449, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 449

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 449 (RTL 12), en strings 118 — zez15 100%, kck28 100%, kck29 100%, nmq14 100%, sab draft, live=False. Kul ab **425 bhasha draft 100%** hain (pichli 421 + nayi 4). **PASS: sab jaanch sahi.** Key parity alag jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match.

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli variants hain, kareebi base par pehle se established disha-variant forms ka sangam (merge) karke bane draft hain; jhootha native shabd kahin nahi ghada — zez15 mein ek-disha wali verbatim (North 10, South 25, West 14), do-disha wali 11 pairwise merge se verbatim (zez11 se 1, zez8 se 1, zez6 se 9), teeno dishaon se badli koi string mili hi nahi; auth.otp_note mein North pasiwedhi + South nyangwe, how_it_works.step_4_body mein North Ona + West rimwe nerimwe, 4 availability strings mein South ikozvino rakha West nhasi nahi (zez6 precedent), East (zez4) signature forms 0; kck28 mein North-only 10 (ona/taura/nzwisisa), South-only 4 (ruchiva, vona), South+West errors.invalid_input kck10 se verbatim (vona + mahwi), teeno-disha takraav sirf robot.greeting mein — pairwise precedent 2/3 sei ke haq mein (kck20 sei > seiko, kck14 sei > drop), isliye sei rakha, East (cherechedza, senyi) aur Kalanga forms 0; kck29 mein 18 ek-disha verbatim, 13 do-disha (kck21 se 4, kck15 se 5 — jawab mein North shandula/shandulo jeeta West dabila nahi, South+West 4 kck19 ke faislon se bina East form — nav.home mein South kanyi jeeta West ng'umba nahi), 3 teeno-disha (rules.rule_country word-level jod West mushango + North rinodumilwa + South ngwenu, India barkarar — poori file mein yahi ekmatra string kisi source mein hu-ba-hu nahi; auth.otp_note aur legal.risk_disclaimer_body mein person-slot par North nthu/nthu wose chuna kyunki dono North pairwise precedent nthu chunte hain), East forms 0; nmq14 mein ek-disha 32 verbatim (North 7, South 18, West 7 — nav.home = West Ingumba, East Musha nahi), North+South 5 nmq10 se verbatim, South+West rules.disclaimer nmq9 se verbatim (us string par East unchanged tha), teeno-disha sirf errors.invalid_input word-level joda bina same-slot takraav (West ululamisa + North mawhi + South kakale), East signature forms 0. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

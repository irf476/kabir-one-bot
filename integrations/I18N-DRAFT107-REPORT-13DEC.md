# I18N Draft 107 — 13 Dec 2026

Zezuru North East West, Karanga North East West, Kalanga North East West aur Nambya North East West anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/zez13.json` — Zezuru North East West draft, 118/118 (base zez se 51 strings alag)
- `i18n/locales/kck24.json` — Karanga North East West draft, 118/118 (base kck se 15 alag)
- `i18n/locales/kck25.json` — Kalanga North East West draft, 118/118 (base kck2 se 37 alag)
- `i18n/locales/nmq12.json` — Nambya North East West draft, 118/118 (base nmq se 28 alag)
- `i18n/languages.json` — chaaron nayi entry (kul suchi 429 → 433, RTL 12), status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 433

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 433 (RTL 12), en strings 118 — zez13 100%, kck24 100%, kck25 100%, nmq12 100%, sab draft, live=False. Kul ab **409 bhasha draft 100%** hain (pichli 405 + nayi 4). **PASS: sab jaanch sahi.** Key parity alag jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match.

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli variants hain, kareebi base par pehle se established disha-variant forms ka sangam (merge) karke bane draft hain; jhootha native shabd kahin nahi ghada — zez13 mein zez12 (East West) par North (zez3: ona, imeyiri/pasiwedhi/webhusaiti, akaunti yako wega, isa miganhu) word-level joda, ekmatra overlap `how_it_works.step_4_body` par dono badlav jode ("Ona odha rimwe nerimwe, …"), availability par zez12 ka East `nyamusi` faisla barkarar (West `nhasi` nahi); kck24 mein kck22 (East West) par North (kck4) joda — North ke ona/taura/nzwisisa East ke through pehle se maujood the, isliye asal North jod sirf greeting raha aur takraav mein kck12/kck14 precedent se North `sei` chuna (East `senyi` aur West senyi-drop nahi), East `cherechedza` + West `mahwi` sanyog barkarar; kck25 mein kck23 (East West) par North (kck5 Lilima: shala, shandula/shandulo, dumila/duma, nthu, iphiri, dwilila mbeli) joda, same-slot takraav par kck13/kck15 precedent se North roop chuna (answer shandula/shandulo — East handula/West dabila nahi, person nthu — West nnu nahi), East `akhawunti` aur West shango/linga/leba/tjini/ng'umba/ikaale/mahhuba barkarar; nmq12 mein nmq11 (East West) par North (nmq3: mawhi, tengisa) joda, 3 overlap strings par North aur East/West roop alag shabd-slot par the isliye dono rakhe (nmq6/nmq7 precedent), nav.home par East `Musha` faisla barkarar (West Ingumba nahi). Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

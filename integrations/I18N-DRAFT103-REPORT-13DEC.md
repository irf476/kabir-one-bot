# I18N Draft 103 Report — 13 Dec 2026

Zezuru North South, Karanga North South, Kalanga North South aur Nambya North South anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/zez11.json` — Zezuru North South draft, 118/118 (base zez se 46 strings alag)
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/kck20.json` — Karanga North South draft, 118/118 (base kck se 16 strings alag)
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/kck21.json` — Kalanga North South draft, 118/118 (base kck2 se 27 strings alag)
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/nmq10.json` — Nambya North South draft, 118/118 (base nmq se 32 strings alag)
- `~/workspace/goals/kabir-one-bot/files/i18n/languages.json` — chaaron nayi entry jodi (kul suchi 413 → 417, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 417

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 417 (RTL 12), en strings 118 — zez11 100%, kck20 100%, kck21 100%, nmq10 100%, sab draft, live=False. Kul ab **393 bhasha draft 100%** hain (pichli 389 + nayi 4). **PASS: sab jaanch sahi.**
Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match.

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli variants hain, kareebi base par pehle se established North aur South variant forms ka sangam (merge) karke bane draft hain; jhootha native shabd kahin nahi ghada.
- zez11: North (zez3, 12 strings: ona, imeyiri/pasiwedhi/webhusaiti spelling, akaunti yako wega, isa miganhu) + South (zez2, 35 strings: ndapota, -ose, rava, gashira, mitemo, apa, ikozvino, nyangwe, musha, rubatsiro). Ekmatra overlap auth.otp_note mein dono badlav alag shabdon par the (pasiwedhi + nyangwe), jod diye; koi takraav chunna nahi pada.
- kck20: North (kck4, 11 strings: sei, ona/anoonekwa/inoonekwa, taura, nzwisisa) + South (kck3, 5 strings: ruchiva, vona ×4). Ekmatra overlap robot.greeting mein ek hi slot par North sei chuna, South seiko nahi — sei wider standard-Shona form hai, seiko Masvingo-marked hai; South pehchan ruchiva+vona mein barkarar. Kalanga forms import nahi kiye.
- kck21: North (kck5, 13 strings: shala, shandula/shandulo, dumila/duma, nthu, iphiri, dwilila mbeli) + South (kck7, 21 strings: ngwenu, nhu, kanyi, ngeno, milayo). 7 overlap mein 5 strings par alag shabdon ke badlav jode (Milayo yeiphiri, shala+milayo, ndinoduma+milayo, milayo ili+kuiduma, rinodumilwa+ngwenu); person slot par North nthu chuna, South nhu nahi, dono takraav strings (auth.otp_note, legal.risk_disclaimer_body) mein ek jaisa rakha.
- nmq10: North (nmq3, 13 strings: mawhi, tengisa forms) + South (nmq2, 25 strings: bona, mazhuba, yose/wose, unhu, kakale, zw- spelling). 6 overlap strings mein dono badlav alag shabdon par the, word-level jod diye (mawhi+kakale, Kutengisa/utengise + unhu wose/yose/Zwakaitika/zwiyero); kisi ek taraf ko chunna nahi pada, South zw- spelling ek jaise rakhi. Kalanga forms import nahi kiye.
Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

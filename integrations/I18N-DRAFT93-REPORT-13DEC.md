# I18N Draft 93 Report — 13 Dec 2026

Zezuru South West, Karanga South West, Kalanga West aur Nambya West anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/zez6.json` — Zezuru South West (chiZezuru South West) draft, 118/118
- `i18n/locales/kck10.json` — Karanga South West (chiKaranga South West) draft, 118/118
- `i18n/locales/kck11.json` — Kalanga West (chiKalanga West) draft, 118/118
- `i18n/locales/nmq5.json` — Nambya West (chiNambya West) draft, 118/118
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 373 → 377, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 377

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 377 (RTL 12), en strings 118 — **zez6 100%, kck10 100%, kck11 100%, nmq5 100%**, sab draft, live=False. Kul ab **353 bhasha draft 100%** hain (pichli 349 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, 4/7/15/25 ankde rules mein maujood.

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli variants hain, kareebi base par sirf pakke maloom boli-shabd/spelling badal kar bane draft hain — zez6 base zez se 50/118 alag (dakshini ndapota/-ose/rava/gashira/mitemo/apa/ikozvino/rubatsiro + paschimi rimwe nerimwe/tarisa/kushanda/mamiriro/chengetedza mari yako kutanga/tangira/enda mberi/ruchiva/meseji ka sangam; overlap strings mein dono jode), kck10 base kck se 6/118 alag (dakshini ruchiva/vona/seiko + paschimi mahwi; kck3 South se sirf 1 string alag), kck11 base kck2 se 19/118 alag (shango, dabila, linga, nnu, leba, tjini greeting mein, ng'umba, ikaale, mahhuba; kck5/kck7/kck9 ke khaas roop nahi dohraye), nmq5 base nmq se 9/118 alag (ipya, ngweno, lulamisa, ose, ingumba, chishoma, chimwe, bhuza; nmq2/nmq3/nmq4 ke khaas roop aur Kalanga roop import nahi kiye). Jhootha native shabd kahin nahi ghada; har file ke `_meta.note` mein native review ki shart saaf hai. Native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

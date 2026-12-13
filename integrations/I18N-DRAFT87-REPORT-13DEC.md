# I18N Draft 87 — Zezuru North, Karanga North, Kalanga North, Nambya South (13 Dec 2026)

Chaaron anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/zez3.json` — Zezuru North draft, 118/118 (base zez se 12 strings alag; zez2 South se 46 alag)
- `i18n/locales/kck4.json` — Karanga North draft, 118/118 (base kck se 11 strings alag)
- `i18n/locales/kck5.json` — Kalanga North draft, 118/118 (base kck2 se 13 strings alag)
- `i18n/locales/nmq2.json` — Nambya South draft, 118/118 (base nmq se 25 strings alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 349 → 353, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 353

## Coverage (asal `check_i18n.py` chalaya, exit 0)
Bhasha kul 353 (RTL 12), en strings 118 — zez3 100%, kck4 100%, kck5 100%, nmq2 100%, sab draft, live=False. Kul ab 329 bhasha draft 100% hain (pichli 325 + nayi 4). PASS: sab jaanch sahi. Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, 4/7/15/25 ankde rules mein maujood.

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron Zimbabwe boli variants hain, kareebi base par sirf pakke maloom boli-shabd/spelling badal kar bane draft hain:
- zez3 base zez se 12/118 alag (vona→ona, imeyiri/pasiwedhi/webhusaiti spelling, Batanidza akaunti yako wega, Isa miganhu yako); dakshini roop ndapota/-ose/rava/gashira/mitemo/apa/ikozvino/nyangwe/musha/rubatsiro nahi liye, uttari ndokumbira/-ese/verenga/gamuchira/mirau/pano/zvino/kunyangwe/kumba/rutsigiro barkarar.
- kck4 base kck se 11/118 alag (senyi→sei, vona→ona, reva→taura, zwisisa→nzwisisa); dakshini Masvingo seiko/ruchiva/vona aur Kalanga mali/bona/ndakumbila/mazhuba/gole/batsha nahi laaye.
- kck5 base kck2 se 13/118 alag (pakke Lilima-area roop: shala, shandula/shandulo, dumila/duma, nthu, iphiri, dwilila mbeli; datho jaan-boojh kar level ke liye nahi liya).
- nmq2 base nmq se 25/118 alag (Vona→Bona, mazuva→mazhuba, yese/wese→yose/wose, munhu→unhu, zvakare→kakale, shabd-shuruaat zv-→zw- spelling); Kalanga mali/ndakumbila/batsha/gole/dzose import nahi kiye.
Jhootha native shabd kahin nahi ghada; har file ke `_meta.note` mein native review ki shart saaf hai. Native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

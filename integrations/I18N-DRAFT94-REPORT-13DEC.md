# I18N Draft 94 Report — 13 Dec 2026

Ndau South East, Manyika North East, Korekore North East aur Tawara North East
anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc7.json` — Ndau South East draft, 118/118 (base ndc2, 61 strings alag)
- `locales/mxc7.json` — Manyika North East draft, 118/118 (base mxc, 42 strings alag)
- `locales/koc7.json` — Korekore North East draft, 118/118 (base koc, 62 strings alag)
- `locales/taw7.json` — Tawara North East draft, 118/118 (base taw2, 22 strings alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 377 → 381, RTL 12),
  sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 381

## Coverage (asal check_i18n.py chalaya, exit 0)
- Bhasha kul 381 (RTL 12), en strings 118
- ndc7 100%, mxc7 100%, koc7 100%, taw7 100% — sab draft, live=False
- Kul ab **357 bhasha draft 100%** hain (pichli 353 + nayi 4)
- **PASS: sab jaanch sahi**
- Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0,
  `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi,
  India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf,
  4/7/15/25 ankde rules mein maujood

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk
disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker
licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi
manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise,
brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli variants hain, kareebi base par sirf pakke maloom
boli-shabd/spelling badal kar bane draft hain:
- ndc7 base ndc2 se 61/118 alag (dakshini ndc3: -eshe, ngesure, metsa,
  kubvira, hlala, kudai nge-, isusu + poorvi ndc5: ch→c spelling, mare,
  besero, vereketa, shangu; takraav par mare eshe / anohlala chuna)
- mxc7 base mxc se 42/118 alag (uttari mxc3: -ngo- present + dono se
  kubwa/watengi + poorvi mxc4: senyi greeting mein; takraav note mein)
- koc7 base koc se 62/118 alag (uttari koc3: njodzi/mirayiro/danho/muzana/
  kunyoresa, zvino, pamba, gadzira akaunti, -ose + poorvi koc4:
  betsera/rubetsero, reva/tirevai, vona, zima, zosera, watengi, dzese, senyi)
- taw7 base taw2 se 22/118 alag (uttari taw3: mhoroi, tawura/tawurai,
  mutauro wekunyumba, pindai/yenyu, seiko + poorvi taw5: mwakadii, ndapota,
  kumusha, zarura, pfuurira, nekukasika, zvekare, rubatsiro, rurimi, zvino)
Jhootha native shabd kahin nahi ghada; har file ke `_meta.note` mein native
review ki shart saaf hai. Native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi;
agli planned bhashaon ka draft usi kram mein hoga.

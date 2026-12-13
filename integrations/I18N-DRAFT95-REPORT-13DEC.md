# I18N Draft 95 Report — 13 Dec 2026

Zezuru North East, Karanga North East, Kalanga North East aur Nambya North
East anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez7.json` — Zezuru North East draft, 118/118 (base zez, 36 strings alag)
- `locales/kck12.json` — Karanga North East draft, 118/118 (base kck, 15 strings alag)
- `locales/kck13.json` — Kalanga North East draft, 118/118 (base kck2, 26 strings alag)
- `locales/nmq6.json` — Nambya North East draft, 118/118 (base nmq, 21 strings alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 381 → 385, RTL 12),
  sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 385

## Coverage (asal check_i18n.py chalaya, exit 0)
- Bhasha kul 385 (RTL 12), en strings 118
- zez7 100%, kck12 100%, kck13 100%, nmq6 100% — sab draft, live=False
- Kul ab **361 bhasha draft 100%** hain (pichli 357 + nayi 4)
- **PASS: sab jaanch sahi**
- Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0,
  `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi,
  India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf,
  har key ke ankde en.json se match (risk 4% / objective 7% / capital
  15–25% samet)

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk
disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker
licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi
manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise,
brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli variants hain, kareebi base par North aur East dono ke
pakke maloom boli-shabd/spelling badlav ka sangam (merge) karke bane
draft hain; har badli string North ya East file se hu-ba-hu li gayi hai:
- zez7 base zez se 36/118 alag (uttari zez3: ona, imeyiri/pasiwedhi/
  webhusaiti spelling, akaunti yako wega, isa miganhu + poorvi zez4:
  njodzi, yambiro, nyamusi, reva/ureve, mubetseri, mutauro, mashandiro
  ayo, wa- roop; takraav koi nahi, overlap 0)
- kck12 base kck se 15/118 alag (North+East saanjha: ona/anoonekwa/
  inoonekwa, taura, nzwisisa + poorvi cherechedza spelling + uttari sei;
  takraav greeting mein sei chuna, Manyika senyi nahi liya; Kalanga
  roop import nahi)
- kck13 base kck2 se 26/118 alag (uttari kck5 Lilima: shala, shandula/
  shandulo, dumila/duma, nthu, iphiri, dwilila mbeli + poorvi kck9:
  akhawunti spelling; takraav wali 10 strings mein North roop chune,
  East ke handula/bvuma/khetha/tjiphiri/yendila mbeli nahi liye —
  native NE review is chunav ki pushti kare; Karanga roop import nahi)
- nmq6 base nmq se 21/118 alag (uttari nmq3: mawhi, tengisa stem +
  poorvi nmq4: musha, gole, mbvunzo, pindula, tobela, bala, banhu kose,
  tambula; dono ne hero.disclaimer aur legal.risk_disclaimer_body alag
  shabdon par badle the, dono roop jod diye, chunna nahi pada)
Jhootha native shabd kahin nahi ghada; har file ke `_meta.note` mein native
review ki shart saaf hai. Native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi;
agli planned bhashaon ka draft usi kram mein hoga.

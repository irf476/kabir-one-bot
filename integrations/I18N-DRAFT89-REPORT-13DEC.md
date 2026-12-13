# I18N Draft 89 Report — 13 Dec 2026

Zezuru East, Karanga East, Kalanga South aur Nambya North anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/zez4.json` — Zezuru East (chiZezuru East) draft, 118/118, base `zez.json` se 24 strings alag
- `locales/kck6.json` — Karanga East (chiKaranga East) draft, 118/118, base `kck.json` se 14 strings alag
- `locales/kck7.json` — Kalanga South (chiKalanga South) draft, 118/118, base `kck2.json` se 21 strings alag
- `locales/nmq3.json` — Nambya North (chiNambya North) draft, 118/118, base `nmq.json` se 13 strings alag
- `languages.json` — chaaron nayi entry jodi (kul suchi 357 → 361, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 361

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 361 (RTL 12), en strings 118 — **zez4 100%, kck6 100%, kck7 100%, nmq3 100%**, sab draft, live=False. Kul ab **337 bhasha draft 100%** hain (pichli 333 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, 4/7/15/25 ankde rules mein maujood.

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli variants hain, kareebi base par sirf pakke maloom boli-shabd/spelling badal kar bane draft hain — zez4 base zez se 24/118 alag (Manyika-contact roop: njodzi, yambiro, nyamusi, reva, mubetseri, mutauro, mashandiro ayo, watengi; zez2 South aur zez3 North ke khaas roop nahi liye), kck6 base kck se 14/118 alag (ona/anoonekwa/inoonekwa, taura, nzwisisa, cherechedza; Manyika senyi greeting barkarar, Kalanga roop import nahi), kck7 base kck2 se 21/118 alag (ngwenu, nhu/nhu wose, Kanyi, ngeno, milayo; uttari Lilima roop nahi dohraye, base Kalanga roop barkarar), nmq3 base nmq se 13/118 alag (mawhi, tengisa; nmq2 dakshini aur Kalanga roop nahi liye, core Nambya roop barkarar). Jhootha native shabd kahin nahi ghada; har file ke `_meta.note` mein native review ki shart saaf hai. Native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

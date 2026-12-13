# I18N Draft 86 Report — 13 Dec 2026

Ndau South, Manyika North, Korekore North aur Tawara North anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc3.json` — Ndau South (chiNdau South) draft, 118/118, base `ndc2.json` se 19 strings alag
- `locales/mxc3.json` — Manyika North (ChiManyika North) draft, 118/118, base `mxc.json` se 41 strings alag
- `locales/koc3.json` — Korekore North (chiKorekore North) draft, 118/118, base `koc.json` se 47 strings alag
- `locales/taw3.json` — Tawara North (chiTawara North) draft, 118/118, base `taw2.json` se 8 strings alag
- `languages.json` — chaaron nayi entry jodi (kul suchi 345 → 349, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 349

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 349 (RTL 12), en strings 118 — ndc3 100%, mxc3 100%, koc3 100%, taw3 100%, sab draft, live=False. Kul ab **325 bhasha draft 100%** hain (pichli 321 + nayi 4). **PASS: sab jaanch sahi.**
Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, 4/7/15/25 ankde rules mein maujood.

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron Zimbabwe Shona-parivaar boli variants hain, kareebi base par sirf pakke maloom boli-shabd/spelling badal kar bane draft hain — ndc3 base ndc2 se 19/118 alag (dakshini/Mozambique-side roop: -eshe, ngesure, metsa, kubvira, hlala, kudai nge-, isusu), mxc3 base mxc se 41/118 alag (uttari ChiManyika -ngo- present spelling, kubwa, wa-; dakshini senyi/nyamusi istemal nahi; -ngo- spelling uchchaaran-aadhaarit hai, likhit istemal native review hi pakka karega), koc3 base koc se 47/118 alag (kuwanikwa, zvino, njodzi hombe, pamba, gadzira akaunti, nguva ipi zvayo; dakshini koc2 roop ngozi/mirau/nhanho/pazana nahi dohrāye), taw3 base taw2 se 8/118 alag (mhoroi/makadiiwo, tawurai, mutauro wekunyumba, respectful-plural vhurai/pindai/yenyu). Jhootha native shabd kahin nahi ghada; har file ke `_meta.note` mein native review ki shart saaf hai. Native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

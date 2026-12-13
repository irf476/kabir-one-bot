# I18N Draft 118 Report — 13 Dec 2026

Ndau Central, Manyika North Central, Korekore North Central aur Tawara North Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/ndc19.json` — Ndau Central draft, 118/118 (base ndc2 se 62 strings alag; ndc18 North South East West se 10 alag)
- `i18n/locales/mxc19.json` — Manyika North Central draft, 118/118 (central mxc18 se 15 alag; north mxc3 se 18 alag; base mxc se 40 alag)
- `i18n/locales/koc19.json` — Korekore North Central draft, 118/118 (central koc18 se 39 alag; north koc3 se 38 alag; base koc se 59 alag)
- `i18n/locales/taw19.json` — Tawara North Central draft, 118/118 (central taw18 se 9 alag; north taw3 se 13 alag; base taw2 se 19 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 473 → 477, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 477, duplicate code 0

## Coverage (asal `check_i18n.py` chalaya, exit 0)
Bhasha kul 477 (RTL 12), en strings 118 — ndc19 100%, mxc19 100%, koc19 100%, taw19 100%, sab draft, live=False. Kul ab **453 bhasha draft 100%** hain (pichli 449 + nayi 4). **PASS: sab jaanch sahi.**
Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki kisi purani file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli variants hain, kareebi base par pehle se established disha-variant forms ka sangam (merge) karke bane draft hain; jhootha native shabd kahin nahi ghada — ndc19 Ndau Central santulit middle merge hai (mxc18/koc18/taw18 Central tareeka): shared/multi-direction 50 strings ndc18 merged roop mein, single-direction slots aadhe rakhe (North 2/4, South 1/2, East 7/13, West 2/3) aur 10 slots base ndc2 par wapas, taaki koi disha haavi na ho aur ye ndc18 ki copy na bane. mxc19/koc19/taw19 North Central hain: jahan North aur Central alag the (mxc 33, koc 77, taw 22 slots), lagbhag aadhe slots par established North form verbatim liya (15/39/9) aur baaki par Central form rakha — North ki taraf jhukaav hai par na North ki copy hai na Central ki. Ye composite alag se attested boli nahi hain. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 91 Report — 13 Dec 2026

Zezuru West, Karanga West, Kalanga East aur Nambya East anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/zez5.json` — Zezuru West (chiZezuru West) draft, 118/118
- `i18n/locales/kck8.json` — Karanga West (chiKaranga West) draft, 118/118
- `i18n/locales/kck9.json` — Kalanga East (chiKalanga East) draft, 118/118
- `i18n/locales/nmq4.json` — Nambya East (chiNambya East) draft, 118/118
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 365 → 369, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 369

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 369 (RTL 12), en strings 118 — zez5 100%, kck8 100%, kck9 100%, nmq4 100%, sab draft, live=False. Kul ab **345 bhasha draft 100%** hain (pichli 341 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, 4/7/15/25 ankde rules mein maujood.

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli variants hain, kareebi base par sirf pakke maloom boli-shabd/spelling badal kar bane draft hain — zez5 base zez se 24/118 alag (nhasi, rimwe nerimwe, tarisa/tariswa, kushanda, mamiriro, yakamirira, Chengetedza mari yako kutanga, Tangira pano, Enda mberi, mumaoko ako, paruchiva, Titumirei meseji; zez2/zez3/zez4 ke khaas roop nahi dohraye), kck8 base kck se sirf 2/118 alag (mashoko→mahwi, greeting se Manyika senyi hataya; isse zyada western-only roop bina jhootha native shabd ghade verify nahi hue, Kalanga/Ndebele roop import nahi kiye), kck9 base kck2 se 23/118 alag (akhawunti, handula/n'handulo, bvuma, Khetha, tjiphiri, Yendila mbeli; kck5 Lilima aur kck7 dakshini roop nahi dohraye), nmq4 base nmq se 10/118 alag (musha, gole, mbvunzo, pindula, tobela, bala/ubale/Ndabala, banhu kose, tambula; nmq2 dakshini aur nmq3 uttari roop nahi dohraye). Jhootha native shabd kahin nahi ghada; har file ke `_meta.note` mein native review ki shart saaf hai. Native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

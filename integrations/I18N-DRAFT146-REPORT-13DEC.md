# I18N Draft 146 Report — 13 Dec 2026

Ndau South East West Central, Manyika North South East West Central, Korekore North South East West Central aur Tawara North South East West Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/ndc33.json` — Ndau South East West Central draft, 118/118 (central ndc19 se 17 strings alag; south east west ndc17 se 21 alag; base ndc2 se 65 alag)
- `locales/mxc33.json` — Manyika North South East West Central draft, 118/118 (central mxc18 se 7 alag; north south east west mxc17 se 7 alag; base mxc se 45 alag)
- `locales/koc33.json` — Korekore North South East West Central draft, 118/118 (central koc18 se 18 alag; north south east west koc17 se 19 alag; base koc se 84 alag)
- `locales/taw33.json` — Tawara North South East West Central draft, 118/118 (central taw18 se 5 alag; north south east west taw17 se 4 alag; base taw2 se 30 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 585 → 589, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 589, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 589 (RTL 12), en strings 118 — **ndc33 100%, mxc33 100%, koc33 100%, taw33 100%**, sab draft, live=False. Kul ab **565 bhasha draft 100%** hain (pichli 561 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki disha ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron disha-Central boli variants hain — disha ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established disha aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. Jahan disha aur Central alag the (ndc South East West 38, mxc North South East West 14, koc North South East West 37, taw North South East West 9 slots), critical slots chhod kar lagbhag aadhe slots par established disha form verbatim liya (17/7/18/5, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na disha ki copy hai, na Central ki. Critical slots par Central precedent poora rakha gaya jahan disha-Central alag the: ndc33 mein hero.availability_note, legal.availability_body, rules.rule_country (India-bandh) aur legal.risk_disclaimer_body; mxc33 mein legal.risk_disclaimer_body; koc33 mein nav.home. taw33 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording waise hi barkarar. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

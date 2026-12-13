# I18N Draft 130 Report — 13 Dec 2026

Ndau North West Central, Manyika South East Central, Korekore South East Central aur Tawara South East Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `i18n/locales/ndc25.json` — Ndau North West Central draft, 118/118 (central ndc19 se 26 strings alag; north west ndc9 se 29 alag; base ndc2 se 59 alag)
- `i18n/locales/mxc25.json` — Manyika South East Central draft, 118/118 (central mxc18 se 15 alag; south east mxc9 se 17 alag; base mxc se 28 alag)
- `i18n/locales/koc25.json` — Korekore South East Central draft, 118/118 (central koc18 se 23 alag; south east koc9 se 25 alag; base koc se 77 alag)
- `i18n/locales/taw25.json` — Tawara South East Central draft, 118/118 (central taw18 se 8 alag; south east taw9 se 10 alag; base taw2 se 30 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 521 → 525, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 525, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 525 (RTL 12), en strings 118 — **ndc25 100%, mxc25 100%, koc25 100%, taw25 100%**, sab draft, live=False. Kul ab **501 bhasha draft 100%** hain (pichli 497 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki disha ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron disha-Central boli variants hain — disha ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established disha aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. Tareeka North Central / South Central / East Central / West Central / North East Central / North West Central jaisa: jahan disha aur Central alag the (ndc North West 55, mxc South East 32, koc South East 48, taw South East 18 slots), critical slots chhod kar lagbhag aadhe slots par established disha form verbatim liya (26/15/23/8, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na disha ki copy hai, na Central ki. Critical slots par Central precedent poora rakha gaya jahan disha-Central alag the: ndc25 mein hero.availability_note, legal.availability_body, rules.rule_country (India-bandh) aur legal.risk_disclaimer_body; mxc25 aur taw25 mein hero.availability_note, legal.availability_body aur rules.rule_country; koc25 mein rules.rule_country aur legal.risk_disclaimer_body. Baaki critical slots (nav.home samet) disha-Central mein alag the hi nahi, isliye wording waise hi barkarar. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

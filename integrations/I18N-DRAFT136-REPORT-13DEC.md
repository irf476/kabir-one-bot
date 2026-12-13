# I18N Draft 136 Report — 13 Dec 2026

Ndau North South Central, Manyika East West Central, Korekore East West Central aur Tawara East West Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc28.json` — Ndau North South Central draft, 118/118 (central ndc19 se 27 strings alag; north south ndc12 se 32 alag; base ndc2 se 52 alag)
- `locales/mxc28.json` — Manyika East West Central draft, 118/118 (central mxc18 se 15 alag; east west mxc12 se 17 alag; base mxc se 30 alag)
- `locales/koc28.json` — Korekore East West Central draft, 118/118 (central koc18 se 26 alag; east west koc12 se 27 alag; base koc se 66 alag)
- `locales/taw28.json` — Tawara East West Central draft, 118/118 (central taw18 se 9 alag; east west taw12 se 11 alag; base taw2 se 24 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 545 → 549, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 549, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 549 (RTL 12), en strings 118 — ndc28 100%, mxc28 100%, koc28 100%, taw28 100%, sab draft, live=False. Kul ab **525 bhasha draft 100%** hain (pichli 521 + nayi 4). **PASS: sab jaanch sahi.**
Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki disha ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron disha-Central boli variants hain — disha ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established disha aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. Jahan disha aur Central alag the (ndc North South 59, mxc East West 32, koc East West 53, taw East West 20 slots), critical slots chhod kar lagbhag aadhe slots par established disha form verbatim liya (27/15/26/9, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na disha ki copy hai, na Central ki. Critical slots par Central precedent poora rakha gaya jahan disha-Central alag the: ndc28 mein paanchon (hero.availability_note, legal.availability_body, rules.rule_country India-bandh, legal.risk_disclaimer_body, nav.home); mxc28 mein hero.availability_note, legal.availability_body aur rules.rule_country; koc28 mein legal.risk_disclaimer_body aur rules.rule_country; taw28 mein legal.risk_disclaimer_body aur nav.home. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

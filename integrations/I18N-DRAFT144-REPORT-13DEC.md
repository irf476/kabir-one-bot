# I18N Draft 144 Report — 13 Dec 2026

Ndau North South West Central, Manyika South East West Central, Korekore South East West Central aur Tawara South East West Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/ndc32.json` — Ndau North South West Central draft, 118/118 (central ndc19 se 25 strings alag; north south west ndc16 se 29 alag; base ndc2 se 60 alag)
- `locales/mxc32.json` — Manyika South East West Central draft, 118/118 (central mxc18 se 13 alag; south east west mxc16 se 16 alag; base mxc se 30 alag)
- `locales/koc32.json` — Korekore South East West Central draft, 118/118 (central koc18 se 13 alag; south east west koc16 se 15 alag; base koc se 82 alag)
- `locales/taw32.json` — Tawara South East West Central draft, 118/118 (central taw18 se 8 alag; south east west taw16 se 7 alag; base taw2 se 29 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 577 → 581, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 581, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 581 (RTL 12), en strings 118 — **ndc32 100%, mxc32 100%, koc32 100%, taw32 100%**, sab draft, live=False. Kul ab **557 bhasha draft 100%** hain (pichli 553 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki disha ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron disha-Central boli variants hain — disha ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established disha aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. Jahan disha aur Central alag the (ndc North South West 54, mxc South East West 29, koc South East West 28, taw South East West 15 slots), critical slots chhod kar lagbhag aadhe slots par established disha form verbatim liya (25/13/13/8, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na disha ki copy hai, na Central ki. Critical slots par Central precedent poora rakha gaya jahan disha-Central alag the: ndc32 mein hero.availability_note, legal.availability_body, rules.rule_country (India-bandh) aur legal.risk_disclaimer_body; mxc32 mein hero.availability_note, legal.availability_body aur rules.rule_country; koc32 mein rules.rule_country aur legal.risk_disclaimer_body. taw32 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording waise hi barkarar. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

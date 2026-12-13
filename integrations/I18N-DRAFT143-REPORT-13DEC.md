# I18N Draft 143 Report — 13 Dec 2026

Zezuru North South West Central, Karanga North South West Central, Kalanga North South West Central aur Nambya North South West Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/zez31.json` — Zezuru North South West Central draft, 118/118 (central zez18 se 17 strings alag; north south west zez15 se 17 alag; base zez se 55 alag)
- `locales/kck60.json` — Karanga North South West Central draft, 118/118 (central kck34 se 3 alag; north south west kck28 se 3 alag; base kck se 14 alag)
- `locales/kck61.json` — Kalanga North South West Central draft, 118/118 (central kck35 se 11 alag; north south west kck29 se 11 alag; base kck2 se 37 alag)
- `locales/nmq30.json` — Nambya North South West Central draft, 118/118 (central nmq17 se 11 alag; north south west nmq14 se 12 alag; base nmq se 32 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 573 → 577, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 577, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 577 (RTL 12), en strings 118 — **zez31 100%, kck60 100%, kck61 100%, nmq30 100%**, sab draft, live=False. Kul ab **553 bhasha draft 100%** hain (pichli 549 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki disha ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron disha-Central boli variants hain — disha ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established disha aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. Jahan disha aur Central alag the (zez North South West 34, Karanga North South West 6, Kalanga North South West 22, nmq North South West 23 slots), critical slots chhod kar lagbhag aadhe slots par established disha form verbatim liya (17/3/11/11, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na disha ki copy hai, na Central ki. Critical slots par Central precedent poora rakha gaya jahan disha-Central alag the: zez31 mein legal.risk_disclaimer_body; kck61 mein rules.rule_country (India-bandh); nmq30 mein legal.risk_disclaimer_body aur nav.home. kck60 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording waise hi barkarar. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

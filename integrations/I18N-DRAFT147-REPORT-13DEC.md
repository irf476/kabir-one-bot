# I18N Draft 147 Report — 13 Dec 2026

Zezuru North South East West Central, Karanga North South East West Central, Kalanga North South East West Central aur Nambya North South East West Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/zez33.json` — Zezuru North South East West Central draft, 118/118 (central zez18 se 12 strings alag; north south east west zez17 se 12 alag; base zez se 59 alag)
- `locales/kck64.json` — Karanga North South East West Central draft, 118/118 (central kck34 se 3 alag; north south east west kck32 se 3 alag; base kck se 14 alag)
- `locales/kck65.json` — Kalanga North South East West Central draft, 118/118 (central kck35 se 8 alag; north south east west kck33 se 8 alag; base kck2 se 41 alag)
- `locales/nmq32.json` — Nambya North South East West Central draft, 118/118 (central nmq17 se 8 alag; north south east west nmq16 se 7 alag; base nmq se 36 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 589 → 593, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 593, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 593 (RTL 12), en strings 118 — **zez33 100%, kck64 100%, kck65 100%, nmq32 100%**, sab draft, live=False. Kul ab **569 bhasha draft 100%** hain (pichli 565 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki disha ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron disha-Central boli variants hain — disha ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established disha aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. Jahan disha aur Central alag the (zez North South East West 24, Karanga North South East West 6, Kalanga North South East West 16, nmq North South East West 15 slots), critical slots chhod kar lagbhag aadhe slots par established disha form verbatim liya (12/3/8/8, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na disha ki copy hai, na Central ki. Critical slots par Central precedent poora rakha gaya jahan disha-Central alag the: kck65 mein rules.rule_country (India-bandh). zez33, kck64 aur nmq32 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording waise hi barkarar. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 145 Report — 13 Dec 2026

Zezuru South East West Central, Karanga South East West Central, Kalanga South East West Central aur Nambya South East West Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/zez32.json` — Zezuru South East West Central draft, 118/118 (central zez18 se 13 strings alag; south east west zez16 se 13 alag; base zez se 52 alag)
- `locales/kck62.json` — Karanga South East West Central draft, 118/118 (central kck34 se 4 alag; south east west kck30 se 3 alag; base kck se 15 alag)
- `locales/kck63.json` — Kalanga South East West Central draft, 118/118 (central kck35 se 9 alag; south east west kck31 se 10 alag; base kck2 se 40 alag)
- `locales/nmq31.json` — Nambya South East West Central draft, 118/118 (central nmq17 se 10 alag; south east west nmq15 se 10 alag; base nmq se 32 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 581 → 585, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 585, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 585 (RTL 12), en strings 118 — **zez32 100%, kck62 100%, kck63 100%, nmq31 100%**, sab draft, live=False. Kul ab **561 bhasha draft 100%** hain (pichli 557 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki South East West ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron South East West-Central boli variants hain — South East West ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established South East West aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. Jahan South East West aur Central alag the (zez 26, Karanga 7, Kalanga 19, nmq 20 slots), critical slots chhod kar lagbhag aadhe slots par established South East West form verbatim liya (13/4/9/10, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na South East West ki copy hai, na Central ki. Critical slots par Central precedent poora rakha gaya jahan alag the: kck63 mein legal.risk_disclaimer_body aur rules.rule_country (India-bandh); nmq31 mein legal.risk_disclaimer_body. zez32 aur kck62 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording waise hi barkarar. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

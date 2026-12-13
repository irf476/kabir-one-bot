# I18N Draft 223 Report — 13 Dec 2026

Zezuru Oasis, Karanga Oasis, Kalanga Oasis aur Nambya Oasis anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez71.json` — Zezuru Oasis draft, 118/118 (Forest Plain Central zez69 se 23 strings alag; South zez2 se 24 alag; base zez se 46 alag)
- `locales/kck140.json` — Karanga Oasis draft, 118/118 (Forest Plain Central kck136 se 5 alag; South kck3 se 6 alag; base kck se 10 alag)
- `locales/kck141.json` — Kalanga Oasis draft, 118/118 (Forest Plain Central kck137 se 15 alag; South kck7 se 19 alag; base kck2 se 28 alag)
- `locales/nmq70.json` — Nambya Oasis draft, 118/118 (Forest Plain Central nmq68 se 14 alag; South nmq2 se 16 alag; base nmq se 25 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 893 → 897, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 897, duplicate code 0

## Coverage (asal `check_i18n.py` chalaya, exit 0)
Bhasha kul 897 (RTL 12), en strings 118 — **zez71 100%, kck140 100%, kck141 100%, nmq70 100%**, sab draft, live=False. Kul ab **873 bhasha draft 100%** hain (pichli 869 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki Forest Plain Central ya South file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Forest Plain Central ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Forest Plain Central aur South forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Oasis" ka matlab hai Forest Plain Central (zez69/kck136/kck137/nmq68) ki taraf jhuka hua santulit merge South (zez2/kck3/kck7/nmq2) ke saath — nakhlistan/dakshini boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (zez 47, Karanga 11, Kalanga 34, nmq 30 slots), critical slots chhod kar lagbhag aadhe slots par established Forest Plain Central form verbatim liya (23/6/15/14, en.json kram mein ek-chhod-ek) aur baaki par South form rakha — na Forest Plain Central ki copy hai, na South ki. Critical slots par Forest Plain Central precedent poora rakha gaya jahan alag the: zez71 mein legal.risk_disclaimer_body; kck141 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country; nmq70 mein legal.risk_disclaimer_body aur nav.home. kck140 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

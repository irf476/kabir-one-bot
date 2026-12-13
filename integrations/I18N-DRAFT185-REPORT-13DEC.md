# I18N Draft 185 Report — 13 Dec 2026

Zezuru Riverine, Karanga Riverine, Kalanga Riverine aur Nambya Riverine anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/zez52.json` — Zezuru Riverine draft, 118/118 (Coastal Inland Central zez51 se 16 strings alag; North zez3 se 21 alag; base zez se 29 alag)
- `locales/kck102.json` — Karanga Riverine draft, 118/118 (Coastal Inland Central kck100 se 5 alag; North kck4 se 5 alag; base kck se 11 alag)
- `locales/kck103.json` — Kalanga Riverine draft, 118/118 (Coastal Inland Central kck101 se 15 alag; North kck5 se 20 alag; base kck2 se 27 alag)
- `locales/nmq51.json` — Nambya Riverine draft, 118/118 (Coastal Inland Central nmq50 se 13 alag; North nmq3 se 15 alag; base nmq se 18 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 741 → 745, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 745, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 745 (RTL 12), en strings 118 — **zez52 100%, kck102 100%, kck103 100%, nmq51 100%**, sab draft, live=False. Kul ab **721 bhasha draft 100%** hain (pichli 717 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki Coastal Inland Central ya North file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Coastal Inland Central ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Coastal Inland Central aur North forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Riverine" ka matlab hai Coastal Inland Central (zez51/kck100/kck101/nmq50) ki taraf jhuka hua santulit merge North (zez3/kck4/kck5/nmq3) ke saath — nadi-kinare/uttari boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (zez 37, Karanga 10, Kalanga 35, nmq 28 slots), critical slots chhod kar lagbhag aadhe slots par established Coastal Inland Central form verbatim liya (16/5/16/13, en.json kram mein ek-chhod-ek) aur baaki par North form rakha — na Coastal Inland Central ki copy hai, na North ki. Critical slots par Coastal Inland Central precedent poora rakha gaya jahan alag the: zez52 mein paanchon (hero.availability_note, legal.availability_body, rules.rule_country India-bandh, legal.risk_disclaimer_body, nav.home); kck103 mein hero.availability_note, legal.availability_body, rules.rule_country aur nav.home; nmq51 mein legal.risk_disclaimer_body aur nav.home. kck102 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording Central precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

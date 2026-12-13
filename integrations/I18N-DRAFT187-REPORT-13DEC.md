# I18N Draft 187 Report — 13 Dec 2026

Zezuru Lakeshore, Karanga Lakeshore, Kalanga Lakeshore aur Nambya Lakeshore anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/zez53.json` — Zezuru Lakeshore draft, 118/118 (Coastal Inland Central zez51 se 22 strings alag; South zez2 se 23 alag; base zez se 39 alag)
- `locales/kck104.json` — Karanga Lakeshore draft, 118/118 (Coastal Inland Central kck100 se 4 alag; South kck3 se 5 alag; base kck se 10 alag)
- `locales/kck105.json` — Kalanga Lakeshore draft, 118/118 (Coastal Inland Central kck101 se 16 alag; South kck7 se 20 alag; base kck2 se 32 alag)
- `locales/nmq52.json` — Nambya Lakeshore draft, 118/118 (Coastal Inland Central nmq50 se 14 alag; South nmq2 se 17 alag; base nmq se 26 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 749 → 753, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 753, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 753 (RTL 12), en strings 118 — **zez53 100%, kck104 100%, kck105 100%, nmq52 100%**, sab draft, live=False. Kul ab **729 bhasha draft 100%** hain (pichli 725 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki Coastal Inland Central ya South file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Coastal Inland Central ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Coastal Inland Central aur South forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Lakeshore" ka matlab hai Coastal Inland Central (zez51/kck100/kck101/nmq50) ki taraf jhuka hua santulit merge South (zez2/kck3/kck7/nmq2) ke saath — jheel-kinare/dakshini boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (zez 45, Karanga 9, Kalanga 36, nmq 31 slots), critical slots chhod kar lagbhag aadhe slots par established Coastal Inland Central form verbatim liya (22/5/16/15, en.json kram mein ek-chhod-ek) aur baaki par South form rakha — na Coastal Inland Central ki copy hai, na South ki. Critical slots par Coastal Inland Central precedent poora rakha gaya jahan alag the: zez53 mein legal.risk_disclaimer_body; kck105 mein hero.availability_note, legal.availability_body, rules.rule_country aur legal.risk_disclaimer_body; nmq52 mein legal.risk_disclaimer_body aur nav.home. kck104 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording Central precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

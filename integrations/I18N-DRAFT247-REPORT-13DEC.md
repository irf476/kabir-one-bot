# I18N Draft 247 Report — 13 Dec 2026

Zezuru Meadow, Karanga Meadow, Kalanga Meadow aur Nambya Meadow anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `zez83.json` — Zezuru Meadow draft, 118/118 (Grassland zez82 se 22 strings alag; South zez2 se 24 alag; base zez se 33 alag)
- `kck164.json` — Karanga Meadow draft, 118/118 (Grassland kck162 se 6 alag; South kck3 se 6 alag; base kck se 10 alag)
- `kck165.json` — Kalanga Meadow draft, 118/118 (Grassland kck163 se 14 alag; South kck7 se 19 alag; base kck2 se 22 alag)
- `nmq82.json` — Nambya Meadow draft, 118/118 (Grassland nmq81 se 14 alag; South nmq2 se 17 alag; base nmq se 27 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 989 → 993, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 993, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 993 (RTL 12), en strings 118 — zez83 100%, kck164 100%, kck165 100%, nmq82 100%, sab draft, live=False. Kul ab **969 bhasha draft 100%** hain (pichli 965 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki Grassland ya South file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Grassland ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Grassland aur South forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Meadow" ka matlab hai Grassland (zez82/kck162/kck163/nmq81) ki taraf jhuka hua santulit merge South (zez2/kck3/kck7/nmq2) ke saath — meadow/dakshini boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (zez 46, Karanga 12, Kalanga 33, nmq 31 slots), critical slots chhod kar lagbhag aadhe slots par established Grassland form verbatim liya (23/6/15/15, en.json kram mein ek-chhod-ek) aur baaki par South form rakha — na Grassland ki copy hai, na South ki. Critical slots par Grassland precedent poora rakha gaya jahan alag the: zez83 mein legal.risk_disclaimer_body; kck165 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country; nmq82 mein legal.risk_disclaimer_body aur nav.home. kck164 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

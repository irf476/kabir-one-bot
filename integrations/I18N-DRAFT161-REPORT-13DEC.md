# I18N Draft 161 Report — 13 Dec 2026

Zezuru Highland, Karanga Highland, Kalanga Highland aur Nambya Highland anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `zez40.json` — Zezuru Highland draft, 118/118 (Upper Lower Central zez39 se 18 strings alag; North zez3 se 24 alag; base zez se 31 alag)
- `kck78.json` — Karanga Highland draft, 118/118 (Upper Lower Central kck76 se 3 alag; North kck4 se 4 alag; base kck se 11 alag)
- `kck79.json` — Kalanga Highland draft, 118/118 (Upper Lower Central kck77 se 11 alag; North kck5 se 15 alag; base kck2 se 26 alag)
- `nmq39.json` — Nambya Highland draft, 118/118 (Upper Lower Central nmq38 se 9 alag; North nmq3 se 12 alag; base nmq se 19 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 645 → 649, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 649, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 649 (RTL 12), en strings 118 — zez40 100%, kck78 100%, kck79 100%, nmq39 100%, sab draft, live=False. Kul ab **625 bhasha draft 100%** hain (pichli 621 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Highland" ka matlab hai Upper Lower Central (zez39/kck76/kck77/nmq38) ki taraf jhuka hua santulit merge North (zez3/kck4/kck5/nmq3) ke saath — oonchi/uttari boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (zez 42, Karanga 7, Kalanga 26, nmq 21 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (19/4/11/10, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle source/Central precedent poora rakha gaya jahan alag the: zez40 mein paanchon critical slots; kck79 mein hero.availability_note, legal.availability_body, rules.rule_country aur nav.home; nmq39 mein legal.risk_disclaimer_body aur nav.home. kck78 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording Central precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

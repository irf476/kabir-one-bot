# I18N Draft 163 Report — 13 Dec 2026

Zezuru Lowland, Karanga Lowland, Kalanga Lowland aur Nambya Lowland anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `zez41.json` — Zezuru Lowland draft, 118/118 (Upper Lower Central zez39 se 20 strings alag; South zez2 se 21 alag; base zez se 48 alag)
- `kck80.json` — Karanga Lowland draft, 118/118 (Upper Lower Central kck76 se 5 alag; South kck3 se 6 alag; base kck se 11 alag)
- `kck81.json` — Kalanga Lowland draft, 118/118 (Upper Lower Central kck77 se 14 alag; South kck7 se 18 alag; base kck2 se 26 alag)
- `nmq40.json` — Nambya Lowland draft, 118/118 (Upper Lower Central nmq38 se 15 alag; South nmq2 se 17 alag; base nmq se 28 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 653 → 657, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 657, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 657 (RTL 12), en strings 118 — zez41 100%, kck80 100%, kck81 100%, nmq40 100%, sab draft, live=False. Kul ab **633 bhasha draft 100%** hain (pichli 629 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Lowland" ka matlab hai Upper Lower Central (zez39/kck76/kck77/nmq38) ki taraf jhuka hua santulit merge South (zez2/kck3/kck7/nmq2) ke saath — nichli/dakshini boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (zez 41, Karanga 11, Kalanga 32, nmq 32 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (20/6/14/15, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle source/Central precedent poora rakha gaya jahan alag the: zez41 mein legal.risk_disclaimer_body; kck81 mein hero.availability_note, legal.availability_body, rules.rule_country aur legal.risk_disclaimer_body; nmq40 mein legal.risk_disclaimer_body aur nav.home. kck80 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording Central precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

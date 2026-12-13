# I18N Draft 399 Report — 13 Dec 2026

Zezuru Flank, Karanga Flank, Kalanga Flank aur Nambya Flank anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez159.json` — Zezuru Flank draft, 118/118 (Slope Central zez158 se 15 strings alag; South zez2 se 17 alag; base zez se 36 alag)
- `locales/kck316.json` — Karanga Flank draft, 118/118 (Slope Central kck314 se 3 alag; South kck3 se 4 alag; base kck se 8 alag)
- `locales/kck317.json` — Kalanga Flank draft, 118/118 (Slope Central kck315 se 9 alag; South kck7 se 14 alag; base kck2 se 25 alag)
- `locales/nmq158.json` — Nambya Flank draft, 118/118 (Slope Central nmq157 se 10 alag; South nmq2 se 12 alag; base nmq se 27 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1597 → 1601, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1601, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1601 (RTL 12), en strings 118 — zez159 100%, kck316 100%, kck317 100%, nmq158 100%, sab draft, live=False. Kul ab **1577 bhasha draft 100%** hain (pichli 1573 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki Slope Central ya South file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Slope Central ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Slope Central aur South forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Flank" ka matlab hai Slope Central (zez158/kck314/kck315/nmq157) ki taraf jhuka hua santulit merge South (zez2/kck3/kck7/nmq2) ke saath — flank/dakshini boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Flank" naam in chaaron family mein pehle use nahi hua; ye naye code wali nayi merge hain. Jahan dono source alag the (zez 32, Karanga 7, Kalanga 23, nmq 22 slots), critical slots par pehle-source form rakha aur baaki differing slots par en.json kram mein ek-chhod-ek pehle-source form liya (kul 17/4/14/12) aur baaki par South form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: zez159 mein legal.risk_disclaimer_body; kck317 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country; nmq158 mein legal.risk_disclaimer_body aur nav.home. kck316 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

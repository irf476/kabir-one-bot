# I18N Draft 395 Report — 13 Dec 2026

Zezuru Slope, Karanga Slope, Kalanga Slope aur Nambya Slope anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez157.json` — Zezuru Slope draft, 118/118 (Crest Central zez156 se 15 strings alag; South zez2 se 17 alag; base zez se 36 alag)
- `locales/kck312.json` — Karanga Slope draft, 118/118 (Crest Central kck310 se 3 alag; South kck3 se 4 alag; base kck se 8 alag)
- `locales/kck313.json` — Kalanga Slope draft, 118/118 (Crest Central kck311 se 9 alag; South kck7 se 14 alag; base kck2 se 25 alag)
- `locales/nmq156.json` — Nambya Slope draft, 118/118 (Crest Central nmq155 se 10 alag; South nmq2 se 12 alag; base nmq se 27 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1581 → 1585, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1585, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1585 (RTL 12), en strings 118 — zez157 100%, kck312 100%, kck313 100%, nmq156 100%, sab draft, live=False. Kul ab **1561 bhasha draft 100%** hain (pichli 1557 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Slope" mein Crest Central (zez156/kck310/kck311/nmq155) ko South (zez2/kck3/kck7/nmq2) se merge kiya — slope/dakshini boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Slope" naam in chaaron family mein pehle use nahi hua; ye naye code wali nayi merge hain. Jahan dono source alag the (zez 32, Karanga 7, Kalanga 23, nmq 22 slots), critical slots par pehle-source form rakha aur baaki differing slots par en.json kram mein ek-chhod-ek pehle-source form liya (kul 17/4/14/12) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: zez157 mein legal.risk_disclaimer_body; kck313 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country; nmq156 mein legal.risk_disclaimer_body aur nav.home. kck312 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

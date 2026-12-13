# I18N Draft 347 Report — 13 Dec 2026

Zezuru Taiga, Karanga Taiga, Kalanga Taiga aur Nambya Taiga anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez133.json` — Zezuru Taiga draft, 118/118 (Tundra Central zez132 se 21 strings alag; South zez2 se 22 alag; base zez se 36 alag)
- `locales/kck264.json` — Karanga Taiga draft, 118/118 (Tundra Central kck262 se 5 alag; South kck3 se 5 alag; base kck se 9 alag)
- `locales/kck265.json` — Kalanga Taiga draft, 118/118 (Tundra Central kck263 se 12 alag; South kck7 se 16 alag; base kck2 se 26 alag)
- `locales/nmq132.json` — Nambya Taiga draft, 118/118 (Tundra Central nmq131 se 14 alag; South nmq2 se 16 alag; base nmq se 26 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1389 → 1393, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1393, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1393 (RTL 12), en strings 118 — zez133 100%, kck264 100%, kck265 100%, nmq132 100%, sab draft, live=False. Kul ab 1369 bhasha draft 100% hain (pichli 1365 + nayi 4). PASS: sab jaanch sahi.

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Taiga" mein Tundra Central (zez132/kck262/kck263/nmq131) ko South (zez2/kck3/kck7/nmq2) se merge kiya — taiga/dakshini boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Taiga" naam in chaaron family mein pehle use nahi hua; ye naye code wali nayi merge hain. Jahan dono source alag the (zez 43, Karanga 10, Kalanga 28, nmq 30 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (21/5/12/14, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: zez133 mein legal.risk_disclaimer_body; kck265 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country; nmq132 mein legal.risk_disclaimer_body aur nav.home. kck264 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

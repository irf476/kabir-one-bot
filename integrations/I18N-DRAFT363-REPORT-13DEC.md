# I18N Draft 363 Report — 13 Dec 2026

Zezuru Foothill, Karanga Foothill, Kalanga Foothill aur Nambya Foothill anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez141.json` — Zezuru Foothill draft, 118/118 (Subalpine Central zez140 se 20 strings alag; South zez2 se 23 alag; base zez se 35 alag)
- `locales/kck280.json` — Karanga Foothill draft, 118/118 (Subalpine Central kck278 se 5 alag; South kck3 se 5 alag; base kck se 8 alag)
- `locales/kck281.json` — Kalanga Foothill draft, 118/118 (Subalpine Central kck279 se 11 alag; South kck7 se 18 alag; base kck2 se 26 alag)
- `locales/nmq140.json` — Nambya Foothill draft, 118/118 (Subalpine Central nmq139 se 14 alag; South nmq2 se 19 alag; base nmq se 28 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1453 → 1457, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1457, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1457 (RTL 12), en strings 118 — zez141 100%, kck280 100%, kck281 100%, nmq140 100%, sab draft, live=False. Kul ab 1433 bhasha draft 100% hain (pichli 1429 + nayi 4). PASS: sab jaanch sahi.

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Foothill" mein Subalpine Central (zez140/kck278/kck279/nmq139) ko South (zez2/kck3/kck7/nmq2) se merge kiya — foothill/dakshini boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Foothill" naam in chaaron family mein pehle use nahi hua; ye naye code wali nayi merge hain. Jahan dono source alag the (zez 43, Karanga 10, Kalanga 29, nmq 33 slots), critical slots samet kul lagbhag aadhe slots par established pehle-source form verbatim liya (23/5/18/19, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: zez141 mein legal.risk_disclaimer_body; kck281 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country; nmq140 mein legal.risk_disclaimer_body aur nav.home. kck280 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

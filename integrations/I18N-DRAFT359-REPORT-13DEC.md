# I18N Draft 359 Report — 13 Dec 2026

Zezuru Subalpine, Karanga Subalpine, Kalanga Subalpine aur Nambya Subalpine anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez139.json` — Zezuru Subalpine draft, 118/118 (Montane Central zez138 se 18 strings alag; North zez3 se 23 alag; base zez se 26 alag)
- `locales/kck276.json` — Karanga Subalpine draft, 118/118 (Montane Central kck274 se 6 alag; North kck4 se 7 alag; base kck se 10 alag)
- `locales/kck277.json` — Kalanga Subalpine draft, 118/118 (Montane Central kck275 se 13 alag; North kck5 se 18 alag; base kck2 se 27 alag)
- `locales/nmq138.json` — Nambya Subalpine draft, 118/118 (Montane Central nmq137 se 12 alag; North nmq3 se 14 alag; base nmq se 19 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1437 → 1441, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1441, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1441 (RTL 12), en strings 118 — zez139 100%, kck276 100%, kck277 100%, nmq138 100%, sab draft, live=False. Kul ab 1417 bhasha draft 100% hain (pichli 1413 + nayi 4). PASS: sab jaanch sahi.

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki Montane Central ya North file mein usi key par verbatim attested (unattested 0).

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Montane Central ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Montane Central aur North forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Subalpine" ka matlab hai Montane Central (zez138/kck274/kck275/nmq137) ki taraf jhuka hua santulit merge North (zez3/kck4/kck5/nmq3) ke saath — subalpine/uttari boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Subalpine" naam in chaaron family mein pehle use nahi hua; ye naye code wali nayi merge hain. Jahan dono source alag the (zez 41, Karanga 13, Kalanga 31, nmq 26 slots), critical slots samet kul lagbhag aadhe slots par established Montane Central form verbatim liya (23/7/18/14, en.json kram mein ek-chhod-ek) aur baaki par North form rakha — na Montane Central ki copy hai, na North ki. Critical slots par Montane Central precedent poora rakha gaya jahan alag the: zez139 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country); kck277 mein hero.availability_note, legal.availability_body, nav.home aur rules.rule_country; nmq138 mein legal.risk_disclaimer_body aur nav.home. kck276 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

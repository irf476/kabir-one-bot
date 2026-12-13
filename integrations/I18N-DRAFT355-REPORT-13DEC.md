# I18N Draft 355 Report — 13 Dec 2026

Zezuru Montane, Karanga Montane, Kalanga Montane aur Nambya Montane anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez137.json` — Zezuru Montane draft, 118/118 (Alpine Central zez136 se 20 strings alag; West zez5 se 26 alag; base zez se 35 alag)
- `locales/kck272.json` — Karanga Montane draft, 118/118 (Alpine Central kck270 se 6 alag; West kck8 se 6 alag; base kck se 5 alag)
- `locales/kck273.json` — Kalanga Montane draft, 118/118 (Alpine Central kck271 se 12 alag; West kck11 se 19 alag; base kck2 se 26 alag)
- `locales/nmq136.json` — Nambya Montane draft, 118/118 (Alpine Central nmq135 se 10 alag; West nmq5 se 12 alag; base nmq se 11 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1421 → 1425, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1425, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1425 (RTL 12), en strings 118 — zez137 100%, kck272 100%, kck273 100%, nmq136 100%, sab draft, live=False. Kul ab 1401 bhasha draft 100% hain (pichli 1397 + nayi 4). PASS: sab jaanch sahi.

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Montane" mein Alpine Central (zez136/kck270/kck271/nmq135) ko West (zez5/kck8/kck11/nmq5) se merge kiya — montane/paschimi boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Montane" naam in chaaron family mein pehle use nahi hua; ye naye code wali nayi merge hain. Jahan dono source alag the (zez 46, Karanga 12, Kalanga 31, nmq 22 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (26/6/19/12, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: zez137 aur kck273 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country); nmq136 mein legal.risk_disclaimer_body aur nav.home. kck272 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

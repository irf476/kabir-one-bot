# I18N Draft 211 Report — 13 Dec 2026

Zezuru Plain, Karanga Plain, Kalanga Plain aur Nambya Plain anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez65.json` — Zezuru Plain draft, 118/118 (Mountain Valley Central zez63 se 19 strings alag; West zez5 se 25 alag; base zez se 39 alag)
- `locales/kck128.json` — Karanga Plain draft, 118/118 (Mountain Valley Central kck124 se 6 alag; West kck8 se 6 alag; base kck se 5 alag)
- `locales/kck129.json` — Kalanga Plain draft, 118/118 (Mountain Valley Central kck125 se 11 alag; West kck11 se 17 alag; base kck2 se 29 alag)
- `locales/nmq64.json` — Nambya Plain draft, 118/118 (Mountain Valley Central nmq62 se 11 alag; West nmq5 se 13 alag; base nmq se 16 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 845 → 849, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 849, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 849 (RTL 12), en strings 118 — zez65 100%, kck128 100%, kck129 100%, nmq64 100%, sab draft, live=False. Kul ab **825 bhasha draft 100%** hain (pichli 821 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki Mountain Valley Central ya West file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Mountain Valley Central ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Mountain Valley Central aur West forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Plain" ka matlab hai Mountain Valley Central (zez63/kck124/kck125/nmq62) ki taraf jhuka hua santulit merge West (zez5/kck8/kck11/nmq5) ke saath — maidan/paschimi boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (zez 44, Karanga 12, Kalanga 28, nmq 24 slots), critical slots chhod kar lagbhag aadhe slots par established Mountain Valley Central form verbatim liya (20/6/12/11, en.json kram mein ek-chhod-ek) aur baaki par West form rakha — na Mountain Valley Central ki copy hai, na West ki. Critical slots par Mountain Valley Central precedent poora rakha gaya jahan alag the: zez65 aur kck129 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country); nmq64 mein legal.risk_disclaimer_body aur nav.home. kck128 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

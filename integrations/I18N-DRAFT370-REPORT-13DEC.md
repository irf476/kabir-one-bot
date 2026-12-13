# I18N Draft 370 Report — 13 Dec 2026

Ndau Piedmont Central, Manyika Lowland, Korekore Lowland aur Tawara Lowland anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc145.json` — Ndau Piedmont Central draft, 118/118 (Piedmont ndc144 se 19 strings alag; Central ndc19 se 20 alag; base ndc2 se 47 alag)
- `locales/mxc145.json` — Manyika Lowland draft, 118/118 (Piedmont Central mxc144 se 10 alag; South mxc2 se 13 alag; base mxc se 20 alag)
- `locales/koc145.json` — Korekore Lowland draft, 118/118 (Piedmont Central koc144 se 24 alag; South koc2 se 29 alag; base koc se 72 alag)
- `locales/taw145.json` — Tawara Lowland draft, 118/118 (Piedmont Central taw144 se 6 alag; South taw4 se 10 alag; base taw2 se 18 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1481 → 1485, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1485, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1485 (RTL 12), en strings 118 — ndc145 100%, mxc145 100%, koc145 100%, taw145 100%, sab draft, live=False. Kul ab 1461 bhasha draft 100% hain (pichli 1457 + nayi 4). PASS: sab jaanch sahi.

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Piedmont Central" (ndc145) ka matlab hai Piedmont (ndc144) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — piedmont-beech boli ki taraf jhukaav; "Lowland" (mxc145/koc145/taw145) mein Piedmont Central (mxc144/koc144/taw144) ko South (mxc2/koc2/taw4) se merge kiya — lowland/dakshini boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Piedmont Central" naam Ndau family mein pehle use nahi hua; "Lowland" naam in teenon family mein pehle mxc41/koc41/taw41 ke liye use ho chuka hai — ye naye code wali alag merge hain, purani files se alag. Jahan dono source alag the (ndc 39, mxc 23, koc 53, taw 16 slots), critical slots par pehle-source form rakha aur baaki differing slots par en.json kram mein ek-chhod-ek pehle-source form liya (kul 20/13/29/10) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: mxc145 aur taw145 mein hero.availability_note, legal.availability_body aur rules.rule_country; koc145 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country. ndc145 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

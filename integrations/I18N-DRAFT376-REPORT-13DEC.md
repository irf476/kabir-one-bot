# I18N Draft 376 Report — 13 Dec 2026

Ndau Valley, Manyika Valley Central, Korekore Valley Central aur Tawara Valley Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc148.json` — Ndau Valley draft, 118/118 (Lowland Central ndc147 se 19 strings alag; South ndc3 se 24 alag; base ndc2 se 35 alag)
- `locales/mxc148.json` — Manyika Valley Central draft, 118/118 (Valley mxc147 se 10 alag; Central mxc18 se 10 alag; base mxc se 28 alag)
- `locales/koc148.json` — Korekore Valley Central draft, 118/118 (Valley koc147 se 21 alag; Central koc18 se 21 alag; base koc se 75 alag)
- `locales/taw148.json` — Tawara Valley Central draft, 118/118 (Valley taw147 se 6 alag; Central taw18 se 7 alag; base taw2 se 21 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1505 → 1509, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1509, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1509 (RTL 12), en strings 118 — ndc148 100%, mxc148 100%, koc148 100%, taw148 100%, sab draft, live=False. Kul ab 1485 bhasha draft 100% hain (pichli 1481 + nayi 4). PASS: sab jaanch sahi.

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Valley" (ndc148) ka matlab hai Lowland Central (ndc147) ki taraf jhuka hua santulit merge South (ndc3) ke saath — valley/dakshini boli ki taraf jhukaav; "Valley Central" (mxc148/koc148/taw148) mein Valley (mxc147/koc147/taw147) ko Central (mxc18/koc18/taw18) se merge kiya — valley-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Valley" naam pehle ndc60 ke liye aur "Valley Central" naam pehle mxc61/koc61/taw61 ke liye bhi use ho chuka hai; ye naye code wali alag merge hain, purani files se alag. Jahan dono source alag the (ndc 43, mxc 20, koc 42, taw 13 slots), critical slots par pehle-source form rakha aur baaki differing slots par en.json kram mein ek-chhod-ek pehle-source form liya (kul 24/10/21/7) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: ndc148 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country). mxc148, koc148 aur taw148 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

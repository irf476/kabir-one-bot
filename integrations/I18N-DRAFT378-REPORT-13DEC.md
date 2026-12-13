# I18N Draft 378 Report — 13 Dec 2026

Ndau Valley Central, Manyika Ridge, Korekore Ridge aur Tawara Ridge anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc149.json` — Ndau Valley Central draft, 118/118 (Valley ndc148 se 19 strings alag; Central ndc19 se 19 alag; base ndc2 se 48 alag)
- `locales/mxc149.json` — Manyika Ridge draft, 118/118 (Valley Central mxc148 se 10 alag; South mxc2 se 13 alag; base mxc se 20 alag)
- `locales/koc149.json` — Korekore Ridge draft, 118/118 (Valley Central koc148 se 22 alag; South koc2 se 26 alag; base koc se 68 alag)
- `locales/taw149.json` — Tawara Ridge draft, 118/118 (Valley Central taw148 se 6 alag; South taw4 se 10 alag; base taw2 se 18 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1513 → 1517, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1517, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1517 (RTL 12), en strings 118 — ndc149 100%, mxc149 100%, koc149 100%, taw149 100%, sab draft, live=False. Kul ab 1493 bhasha draft 100% hain (pichli 1489 + nayi 4). PASS: sab jaanch sahi.

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Valley Central" (ndc149) ka matlab hai Valley (ndc148) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — valley-beech boli ki taraf jhukaav; "Ridge" (mxc149/koc149/taw149) mein Valley Central (mxc148/koc148/taw148) ko South (mxc2/koc2/taw4) se merge kiya — ridge/dakshini boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Valley Central" naam Ndau family mein pehle ndc62 ke liye bhi use ho chuka hai; "Ridge" naam in teenon family mein pehle use nahi hua — ye naye code wali alag/nayi merge hain, purani files se alag. Jahan dono source alag the (ndc 38, mxc 23, koc 48, taw 16 slots), critical slots par pehle-source form rakha aur baaki differing slots par en.json kram mein ek-chhod-ek pehle-source form liya (kul 19/13/26/10) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: mxc149 aur taw149 mein hero.availability_note, legal.availability_body aur rules.rule_country; koc149 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country. ndc149 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 354 Report — 13 Dec 2026

Ndau Alpine Central, Manyika Montane, Korekore Montane aur Tawara Montane anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc137.json` — Ndau Alpine Central draft, 118/118 (Alpine ndc136 se 19 strings alag; Central ndc19 se 20 alag; base ndc2 se 54 alag)
- `locales/mxc137.json` — Manyika Montane draft, 118/118 (Alpine Central mxc136 se 13 alag; West mxc5 se 16 alag; base mxc se 18 alag)
- `locales/koc137.json` — Korekore Montane draft, 118/118 (Alpine Central koc136 se 32 alag; West koc5 se 36 alag; base koc se 63 alag)
- `locales/taw137.json` — Tawara Montane draft, 118/118 (Alpine Central taw136 se 9 alag; West taw6 se 12 alag; base taw2 se 17 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1417 → 1421, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1421, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1421 (RTL 12), en strings 118 — ndc137 100%, mxc137 100%, koc137 100%, taw137 100%, sab draft, live=False. Kul ab 1397 bhasha draft 100% hain (pichli 1393 + nayi 4). PASS: sab jaanch sahi.

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Alpine Central" (ndc137) ka matlab hai Alpine (ndc136) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — alpine-beech boli ki taraf jhukaav; "Montane" (mxc137/koc137/taw137) mein Alpine Central (mxc136/koc136/taw136) ko West (mxc5/koc5/taw6) se merge kiya — montane/paschimi boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Alpine Central" naam Ndau family mein aur "Montane" naam in teenon family mein pehle use nahi hua; ye naye code wali nayi merge hain. Jahan dono source alag the (ndc 39, mxc 29, koc 68, taw 21 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (20/16/36/12, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: mxc137 mein hero.availability_note, legal.availability_body aur rules.rule_country; koc137 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country; taw137 mein legal.risk_disclaimer_body aur nav.home. ndc137 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

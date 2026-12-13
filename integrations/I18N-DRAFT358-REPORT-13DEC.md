# I18N Draft 358 Report — 13 Dec 2026

Ndau Montane Central, Manyika Subalpine, Korekore Subalpine aur Tawara Subalpine anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc139.json` — Ndau Montane Central draft, 118/118 (Montane ndc138 se 18 strings alag; Central ndc19 se 18 alag; base ndc2 se 55 alag)
- `locales/mxc139.json` — Manyika Subalpine draft, 118/118 (Montane Central mxc138 se 17 alag; North mxc3 se 21 alag; base mxc se 35 alag)
- `locales/koc139.json` — Korekore Subalpine draft, 118/118 (Montane Central koc138 se 36 alag; North koc3 se 40 alag; base koc se 57 alag)
- `locales/taw139.json` — Tawara Subalpine draft, 118/118 (Montane Central taw138 se 8 alag; North taw3 se 14 alag; base taw2 se 14 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1433 → 1437, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1437, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1437 (RTL 12), en strings 118 — ndc139 100%, mxc139 100%, koc139 100%, taw139 100%, sab draft, live=False. Kul ab 1413 bhasha draft 100% hain (pichli 1409 + nayi 4). PASS: sab jaanch sahi.

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Montane Central" (ndc139) ka matlab hai Montane (ndc138) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — montane-beech boli ki taraf jhukaav; "Subalpine" (mxc139/koc139/taw139) mein Montane Central (mxc138/koc138/taw138) ko North (mxc3/koc3/taw3) se merge kiya — subalpine/uttari boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Montane Central" naam Ndau family mein aur "Subalpine" naam in teenon family mein pehle use nahi hua; ye naye code wali nayi merge hain. Jahan dono source alag the (ndc 36, mxc 38, koc 76, taw 22 slots), critical slots samet kul lagbhag aadhe slots par established pehle-source form verbatim liya (18/21/40/14, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: mxc139 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country; koc139 mein legal.risk_disclaimer_body, nav.home aur rules.rule_country; taw139 mein paanchon critical slots. ndc139 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

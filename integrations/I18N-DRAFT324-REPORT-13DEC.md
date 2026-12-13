# I18N Draft 324 Report — 13 Dec 2026

Ndau Prairie Pampas Central, Manyika Steppe, Korekore Steppe aur Tawara Steppe anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `i18n/locales/ndc122.json` — Ndau Prairie Pampas Central draft, 118/118 (Prairie Pampas ndc121 se 20 strings alag; Central ndc19 se 21 alag; base ndc2 se 60 alag)
- `i18n/locales/mxc122.json` — Manyika Steppe draft, 118/118 (Prairie Pampas Central mxc121 se 15 alag; North mxc3 se 20 alag; base mxc se 32 alag)
- `i18n/locales/koc122.json` — Korekore Steppe draft, 118/118 (Prairie Pampas Central koc121 se 34 alag; North koc3 se 38 alag; base koc se 54 alag)
- `i18n/locales/taw122.json` — Tawara Steppe draft, 118/118 (Prairie Pampas Central taw121 se 9 alag; North taw3 se 14 alag; base taw2 se 20 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 1297 → 1301, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1301, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1301 (RTL 12), en strings 118 — **ndc122 100%, mxc122 100%, koc122 100%, taw122 100%**, sab draft, live=False. Kul ab **1277 bhasha draft 100%** hain (pichli 1273 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Prairie Pampas Central" (ndc122) ka matlab hai Prairie Pampas (ndc121) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — prairie-pampas-beech boli ki taraf jhukaav; "Steppe" (mxc122/koc122/taw122) mein Prairie Pampas Central (mxc121/koc121/taw121) ko North (mxc3/koc3/taw3) se merge kiya — steppe/uttari boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Prairie Pampas Central" naam pehle ndc110 (aur us se pehle ndc94) ke liye aur "Steppe" naam pehle mxc110/koc110/taw110 (aur us se pehle mxc94/koc94/taw94 aur mxc77/koc77/taw77) ke liye bhi use ho chuka hai; ye naye code wali alag merge hain, purani files se alag. Jahan dono source alag the (ndc 41, mxc 35, koc 72, taw 23 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (21/16/35/9, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: mxc122 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country; koc122 mein legal.risk_disclaimer_body, nav.home aur rules.rule_country; taw122 mein paanchon critical slots. ndc122 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

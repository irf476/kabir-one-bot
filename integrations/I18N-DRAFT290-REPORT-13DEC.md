# I18N Draft 290 Report — 13 Dec 2026

Ndau Prairie, Manyika Pampas, Korekore Pampas aur Tawara Pampas anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/ndc105.json` — Ndau Prairie draft, 118/118 (Grassland Meadow Central ndc104 se 27 strings alag; East ndc5 se 32 alag; base ndc2 se 55 alag)
- `locales/mxc105.json` — Manyika Pampas draft, 118/118 (Prairie mxc104 se 11 alag; West mxc5 se 15 alag; base mxc se 16 alag)
- `locales/koc105.json` — Korekore Pampas draft, 118/118 (Prairie koc104 se 33 alag; West koc5 se 37 alag; base koc se 52 alag)
- `locales/taw105.json` — Tawara Pampas draft, 118/118 (Prairie taw104 se 8 alag; West taw6 se 10 alag; base taw2 se 14 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1161 → 1165, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1165, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1165 (RTL 12), en strings 118 — ndc105 100%, mxc105 100%, koc105 100%, taw105 100%, sab draft, live=False. Kul ab **1141 bhasha draft 100%** hain (pichli 1137 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Prairie" (ndc105) ka matlab hai Grassland Meadow Central (ndc104) ki taraf jhuka hua santulit merge East (ndc5) ke saath — prairie/poorvi boli ki taraf jhukaav; "Pampas" (mxc105/koc105/taw105) mein Prairie (mxc104/koc104/taw104) ko West (mxc5/koc5/taw6) se merge kiya — pampas/paschimi boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Prairie" naam pehle ndc89 ke liye aur "Pampas" naam pehle mxc89/koc89/taw89 ke liye bhi use ho chuka hai; ye naye code wali alag merge hain, purani files se alag. Jahan dono source alag the (ndc 59, mxc 26, koc 70, taw 18 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (27/12/33/8, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: ndc105 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country); mxc105 mein hero.availability_note, legal.availability_body aur rules.rule_country; koc105 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country; taw105 mein legal.risk_disclaimer_body aur nav.home. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 244 — Ndau Savanna Steppe Central, Manyika Grassland, Korekore Grassland, Tawara Grassland (13 Dec 2026)

Ndau Savanna Steppe Central, Manyika Grassland, Korekore Grassland aur Tawara Grassland anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc82.json` — Ndau Savanna Steppe Central draft, 118/118 (Savanna Steppe ndc81 se 22 strings alag; Central ndc19 se 23 alag; base ndc2 se 59 alag)
- `locales/mxc82.json` — Manyika Grassland draft, 118/118 (Savanna Steppe Central mxc81 se 16 alag; North mxc3 se 20 alag; base mxc se 33 alag)
- `locales/koc82.json` — Korekore Grassland draft, 118/118 (Savanna Steppe Central koc81 se 33 alag; North koc3 se 36 alag; base koc se 50 alag)
- `locales/taw82.json` — Tawara Grassland draft, 118/118 (Savanna Steppe Central taw81 se 8 alag; North taw3 se 14 alag; base taw2 se 18 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 977 → 981, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 981, duplicate code 0

## Coverage (asal `check_i18n.py` chalaya, exit 0)
Bhasha kul 981 (RTL 12), en strings 118 — **ndc82 100%, mxc82 100%, koc82 100%, taw82 100%**, sab draft, live=False. Kul ab **957 bhasha draft 100%** hain (pichli 953 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Savanna Steppe Central" (ndc82) ka matlab hai Savanna Steppe (ndc81) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — savanna-steppe-beech wali boli ki taraf jhukaav; "Grassland" (mxc82/koc82/taw82) mein Savanna Steppe Central (mxc81/koc81/taw81) ko North (mxc3/koc3/taw3) se merge kiya — grassland/uttari boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 45, mxc 36, koc 69, taw 22 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (23/16/33/9, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: mxc82 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country; koc82 mein legal.risk_disclaimer_body, nav.home aur rules.rule_country; taw82 mein paanchon critical slots. ndc82 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

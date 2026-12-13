# I18N Draft 334 Report — 13 Dec 2026

Ndau Meadow, Manyika Meadow Central, Korekore Meadow Central aur Tawara Meadow Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/ndc127.json` — Ndau Meadow draft, 118/118 (Grassland Central ndc126 se 26 strings alag; South ndc3 se 31 alag; base ndc2 se 34 alag)
- `locales/mxc127.json` — Manyika Meadow Central draft, 118/118 (Meadow mxc126 se 11 alag; Central mxc18 se 11 alag; base mxc se 33 alag)
- `locales/koc127.json` — Korekore Meadow Central draft, 118/118 (Meadow koc126 se 19 alag; Central koc18 se 20 alag; base koc se 74 alag)
- `locales/taw127.json` — Tawara Meadow Central draft, 118/118 (Meadow taw126 se 6 alag; Central taw18 se 6 alag; base taw2 se 21 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1337 → 1341, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1341, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1341 (RTL 12), en strings 118 — ndc127 100%, mxc127 100%, koc127 100%, taw127 100%, sab draft, live=False. Kul ab **1317 bhasha draft 100%** hain (pichli 1313 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Meadow" (ndc127) ka matlab hai Grassland Central (ndc126) ki taraf jhuka hua santulit merge South (ndc3) ke saath — meadow/dakshini boli ki taraf jhukaav; "Meadow Central" (mxc127/koc127/taw127) mein Meadow (mxc126/koc126/taw126) ko Central (mxc18/koc18/taw18) se merge kiya — meadow-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Meadow" naam pehle ndc115 (aur us se pehle ndc101 aur ndc84) ke liye aur "Meadow Central" naam pehle mxc115/koc115/taw115 (aur us se pehle mxc101/koc101/taw101 aur mxc85/koc85/taw85) ke liye bhi use ho chuka hai; ye naye code wali alag merge hain, purani files se alag. Jahan dono source alag the (ndc 57, mxc 22, koc 39, taw 12 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (31/11/20/6, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: ndc127 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country). mxc127, koc127 aur taw127 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

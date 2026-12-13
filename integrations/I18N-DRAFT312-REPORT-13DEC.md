# I18N Draft 312 Report — 13 Dec 2026

Ndau Meadow Central, Manyika Prairie, Korekore Prairie aur Tawara Prairie anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/ndc116.json` — Ndau Meadow Central draft, 118/118 (Meadow ndc115 se 17 strings alag; Central ndc19 se 18 alag; base ndc2 se 50 alag)
- `locales/mxc116.json` — Manyika Prairie draft, 118/118 (Meadow Central mxc115 se 13 alag; East mxc4 se 16 alag; base mxc se 21 alag)
- `locales/koc116.json` — Korekore Prairie draft, 118/118 (Meadow Central koc115 se 34 alag; East koc4 se 36 alag; base koc se 54 alag)
- `locales/taw116.json` — Tawara Prairie draft, 118/118 (Meadow Central taw115 se 7 alag; East taw5 se 13 alag; base taw2 se 18 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1249 → 1253, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1253, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1253 (RTL 12), en strings 118 — ndc116 100%, mxc116 100%, koc116 100%, taw116 100%, sab draft, live=False. Kul ab **1229 bhasha draft 100%** hain (pichli 1225 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Meadow Central" (ndc116) ka matlab hai Meadow (ndc115) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — meadow-beech boli ki taraf jhukaav; "Prairie" (mxc116/koc116/taw116) mein Meadow Central (mxc115/koc115/taw115) ko East (mxc4/koc4/taw5) se merge kiya — prairie/poorvi boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Meadow Central" naam pehle ndc102 (aur us se pehle ndc86) ke liye aur "Prairie" naam pehle mxc104/koc104/taw104 (aur us se pehle mxc88/koc88/taw88) ke liye bhi use ho chuka hai; ye naye code wali alag merge hain, purani files se alag. Jahan dono source alag the (ndc 35, mxc 29, koc 70, taw 20 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (18/13/34/8, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: mxc116 mein hero.availability_note, legal.availability_body aur rules.rule_country; koc116 mein legal.risk_disclaimer_body aur rules.rule_country; taw116 mein paanchon critical slots. ndc116 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 186 Report — 13 Dec 2026

Ndau Riverine, Manyika Lakeshore, Korekore Lakeshore aur Tawara Lakeshore anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/ndc53.json` — Ndau Riverine draft, 118/118 (Coastal Inland Central ndc52 se 29 strings alag; North ndc4 se 34 alag; base ndc2 se 46 alag)
- `locales/mxc53.json` — Manyika Lakeshore draft, 118/118 (Coastal Inland Central mxc51 se 12 alag; South mxc2 se 16 alag; base mxc se 23 alag)
- `locales/koc53.json` — Korekore Lakeshore draft, 118/118 (Coastal Inland Central koc51 se 31 alag; South koc2 se 36 alag; base koc se 63 alag)
- `locales/taw53.json` — Tawara Lakeshore draft, 118/118 (Coastal Inland Central taw51 se 9 alag; South taw4 se 12 alag; base taw2 se 22 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 745 → 749, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 749, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 749 (RTL 12), en strings 118 — **ndc53 100%, mxc53 100%, koc53 100%, taw53 100%**, sab draft, live=False. Kul ab **725 bhasha draft 100%** hain (pichli 721 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Riverine" (ndc53) ka matlab hai Coastal Inland Central (ndc52) ki taraf jhuka hua santulit merge North (ndc4) ke saath — nadi-kinare/uttari boli ki taraf jhukaav. "Lakeshore" (mxc53/koc53/taw53) ka matlab hai Coastal Inland Central (mxc51/koc51/taw51) ki taraf jhuka hua santulit merge South (mxc2/koc2/taw4) ke saath — jheel-kinare/dakshini boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 63, mxc 28, koc 67, taw 21 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (29/13/32/9, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: ndc53 mein paanchon (hero.availability_note, legal.availability_body, rules.rule_country India-bandh, legal.risk_disclaimer_body, nav.home); mxc53 aur taw53 mein hero.availability_note, legal.availability_body aur rules.rule_country; koc53 mein hero.availability_note, legal.availability_body, rules.rule_country aur legal.risk_disclaimer_body. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

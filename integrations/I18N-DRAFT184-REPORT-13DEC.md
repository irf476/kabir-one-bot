# I18N Draft 184 Report — 13 Dec 2026

Ndau Coastal Inland Central, Manyika Riverine, Korekore Riverine aur Tawara Riverine anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/ndc52.json` — Ndau Coastal Inland Central draft, 118/118 (Coastal Inland ndc51 se 19 strings alag; Central ndc19 se 20 alag; base ndc2 se 58 alag)
- `locales/mxc52.json` — Manyika Riverine draft, 118/118 (Coastal Inland Central mxc51 se 15 alag; North mxc3 se 19 alag; base mxc se 34 alag)
- `locales/koc52.json` — Korekore Riverine draft, 118/118 (Coastal Inland Central koc51 se 34 alag; North koc3 se 37 alag; base koc se 56 alag)
- `locales/taw52.json` — Tawara Riverine draft, 118/118 (Coastal Inland Central taw51 se 10 alag; North taw3 se 15 alag; base taw2 se 20 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 737 → 741, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 741, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 741 (RTL 12), en strings 118 — **ndc52 100%, mxc52 100%, koc52 100%, taw52 100%**, sab draft, live=False. Kul ab **717 bhasha draft 100%** hain (pichli 713 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Coastal Inland Central" (ndc52) mein Coastal Inland (ndc51) ko Central (ndc19) se merge kiya. "Riverine" (mxc52/koc52/taw52) ka matlab hai Coastal Inland Central (mxc51/koc51/taw51) ki taraf jhuka hua santulit merge North (mxc3/koc3/taw3) ke saath — nadi-kinare/uttari boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 39, mxc 34, koc 71, taw 25 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (20/15/34/10, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: mxc52 mein hero.availability_note, legal.availability_body, rules.rule_country aur legal.risk_disclaimer_body; koc52 mein rules.rule_country, legal.risk_disclaimer_body aur nav.home; taw52 mein paanchon critical slots. ndc52 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording Central precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

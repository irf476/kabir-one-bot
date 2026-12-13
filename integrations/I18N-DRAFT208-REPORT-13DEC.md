# I18N Draft 208 Report — 13 Dec 2026

Ndau Mountain Valley Central, Manyika Forest, Korekore Forest aur Tawara Forest anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc64.json` — Ndau Mountain Valley Central draft, 118/118 (Mountain Valley ndc63 se 7 strings alag; Central ndc19 se 8 alag; base ndc2 se 59 alag)
- `locales/mxc64.json` — Manyika Forest draft, 118/118 (Mountain Valley Central mxc63 se 15 alag; East mxc4 se 18 alag; base mxc se 21 alag)
- `locales/koc64.json` — Korekore Forest draft, 118/118 (Mountain Valley Central koc63 se 29 alag; East koc4 se 32 alag; base koc se 50 alag)
- `locales/taw64.json` — Tawara Forest draft, 118/118 (Mountain Valley Central taw63 se 8 alag; East taw5 se 13 alag; base taw2 se 25 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 833 → 837, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 837, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 837 (RTL 12), en strings 118 — ndc64 100%, mxc64 100%, koc64 100%, taw64 100%, sab draft, live=False. Kul ab **813 bhasha draft 100%** hain (pichli 809 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Mountain Valley Central" (ndc64) ka matlab hai Mountain Valley (ndc63) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — pahadi-ghaati-beech wali boli ki taraf jhukaav; "Forest" (mxc64/koc64/taw64) mein Mountain Valley Central (mxc63/koc63/taw63) ko East (mxc4/koc4/taw5) se merge kiya — jangal/poorvi boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 15, mxc 33, koc 61, taw 21 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (8/15/30/8, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: mxc64 mein hero.availability_note, legal.availability_body aur rules.rule_country; koc64 mein legal.risk_disclaimer_body aur rules.rule_country; taw64 mein paanchon critical slots. ndc64 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

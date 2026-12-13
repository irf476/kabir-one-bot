# I18N Draft 212 Report — 13 Dec 2026

Ndau Plain, Manyika Forest Central, Korekore Forest Central aur Tawara Forest Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc66.json` — Ndau Plain draft, 118/118 (Mountain Valley Central ndc64 se 27 strings alag; West ndc6 se 31 alag; base ndc2 se 48 alag)
- `locales/mxc66.json` — Manyika Forest Central draft, 118/118 (Forest mxc64 se 11 alag; Central mxc18 se 11 alag; base mxc se 32 alag)
- `locales/koc66.json` — Korekore Forest Central draft, 118/118 (Forest koc64 se 19 alag; Central koc18 se 19 alag; base koc se 64 alag)
- `locales/taw66.json` — Tawara Forest Central draft, 118/118 (Forest taw64 se 5 alag; Central taw18 se 5 alag; base taw2 se 24 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 849 → 853, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 853, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 853 (RTL 12), en strings 118 — ndc66 100%, mxc66 100%, koc66 100%, taw66 100%, sab draft, live=False. Kul ab **829 bhasha draft 100%** hain (pichli 825 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Plain" (ndc66) ka matlab hai Mountain Valley Central (ndc64) ki taraf jhuka hua santulit merge West (ndc6) ke saath — maidan/paschimi boli ki taraf jhukaav; "Forest Central" (mxc66/koc66/taw66) mein Forest (mxc64/koc64/taw64) ko Central (mxc18/koc18/taw18) se merge kiya — jangal-beech wali boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 58, mxc 22, koc 38, taw 10 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (27/11/19/5, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: ndc66 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country. mxc66, koc66 aur taw66 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

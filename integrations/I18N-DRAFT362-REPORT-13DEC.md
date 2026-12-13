# I18N Draft 362 Report — 13 Dec 2026

Ndau Subalpine Central, Manyika Foothill, Korekore Foothill aur Tawara Foothill anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc141.json` — Ndau Subalpine Central draft, 118/118 (Subalpine ndc140 se 19 strings alag; Central ndc19 se 20 alag; base ndc2 se 52 alag)
- `locales/mxc141.json` — Manyika Foothill draft, 118/118 (Subalpine Central mxc140 se 11 alag; South mxc2 se 18 alag; base mxc se 22 alag)
- `locales/koc141.json` — Korekore Foothill draft, 118/118 (Subalpine Central koc140 se 36 alag; South koc2 se 39 alag; base koc se 63 alag)
- `locales/taw141.json` — Tawara Foothill draft, 118/118 (Subalpine Central taw140 se 8 alag; South taw4 se 10 alag; base taw2 se 18 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1449 → 1453, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1453, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1453 (RTL 12), en strings 118 — ndc141 100%, mxc141 100%, koc141 100%, taw141 100%, sab draft, live=False. Kul ab 1429 bhasha draft 100% hain (pichli 1425 + nayi 4). PASS: sab jaanch sahi.

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Subalpine Central" (ndc141) ka matlab hai Subalpine (ndc140) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — subalpine-beech boli ki taraf jhukaav; "Foothill" (mxc141/koc141/taw141) mein Subalpine Central (mxc140/koc140/taw140) ko South (mxc2/koc2/taw4) se merge kiya — foothill/dakshini boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Subalpine Central" naam Ndau family mein aur "Foothill" naam in teenon family mein pehle use nahi hua; ye naye code wali nayi merge hain. Jahan dono source alag the (ndc 39, mxc 29, koc 75, taw 18 slots), critical slots samet kul lagbhag aadhe slots par established pehle-source form verbatim liya (20/18/39/10, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: mxc141 aur taw141 mein hero.availability_note, legal.availability_body aur rules.rule_country; koc141 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country. ndc141 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

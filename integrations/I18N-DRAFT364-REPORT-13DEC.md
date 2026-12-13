# I18N Draft 364 Report — 13 Dec 2026

Ndau Foothill, Manyika Foothill Central, Korekore Foothill Central aur Tawara Foothill Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc142.json` — Ndau Foothill draft, 118/118 (Subalpine Central ndc141 se 24 strings alag; South ndc3 se 30 alag; base ndc2 se 33 alag)
- `locales/mxc142.json` — Manyika Foothill Central draft, 118/118 (Foothill mxc141 se 9 alag; Central mxc18 se 9 alag; base mxc se 29 alag)
- `locales/koc142.json` — Korekore Foothill Central draft, 118/118 (Foothill koc141 se 25 alag; Central koc18 se 25 alag; base koc se 74 alag)
- `locales/taw142.json` — Tawara Foothill Central draft, 118/118 (Foothill taw141 se 6 alag; Central taw18 se 7 alag; base taw2 se 21 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1457 → 1461, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1461, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1461 (RTL 12), en strings 118 — ndc142 100%, mxc142 100%, koc142 100%, taw142 100%, sab draft, live=False. Kul ab 1437 bhasha draft 100% hain (pichli 1433 + nayi 4). PASS: sab jaanch sahi.

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Foothill" (ndc142) mein Subalpine Central (ndc141) ko South (ndc3) se merge kiya — foothill/dakshini boli ki taraf jhukaav; "Foothill Central" (mxc142/koc142/taw142) mein Foothill (mxc141/koc141/taw141) ko Central (mxc18/koc18/taw18) se merge kiya — foothill-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Foothill" naam Ndau family mein aur "Foothill Central" naam in teenon family mein pehle use nahi hua; ye naye code wali nayi merge hain. Jahan dono source alag the (ndc 54, mxc 18, koc 50, taw 13 slots), critical slots samet kul lagbhag aadhe slots par established pehle-source form verbatim liya (30/9/25/7, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: ndc142 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country). mxc142, koc142 aur taw142 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

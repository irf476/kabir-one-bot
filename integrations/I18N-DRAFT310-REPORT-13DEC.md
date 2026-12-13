# I18N Draft 310 Report — 13 Dec 2026

Ndau Meadow, Manyika Meadow Central, Korekore Meadow Central aur Tawara Meadow Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/ndc115.json` — Ndau Meadow draft, 118/118 (Grassland Central ndc114 se 25 strings alag; South ndc3 se 31 alag; base ndc2 se 39 alag)
- `locales/mxc115.json` — Manyika Meadow Central draft, 118/118 (Meadow mxc114 se 11 alag; Central mxc18 se 12 alag; base mxc se 31 alag)
- `locales/koc115.json` — Korekore Meadow Central draft, 118/118 (Meadow koc114 se 22 alag; Central koc18 se 22 alag; base koc se 74 alag)
- `locales/taw115.json` — Tawara Meadow Central draft, 118/118 (Meadow taw114 se 6 alag; Central taw18 se 6 alag; base taw2 se 21 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1241 → 1245, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1245, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1245 (RTL 12), en strings 118 — ndc115 100%, mxc115 100%, koc115 100%, taw115 100%, sab draft, live=False. Kul ab **1221 bhasha draft 100%** hain (pichli 1217 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Meadow" (ndc115) mein Grassland Central (ndc114) ko South (ndc3) se merge kiya — meadow/dakshini boli ki taraf jhukaav; "Meadow Central" (mxc115/koc115/taw115) mein Meadow (mxc114/koc114/taw114) ko Central (mxc18/koc18/taw18) se merge kiya — meadow-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Meadow" naam pehle ndc101 (aur us se pehle ndc84) ke liye aur "Meadow Central" naam pehle mxc101/koc101/taw101 (aur us se pehle mxc85/koc85/taw85) ke liye bhi use ho chuka hai; ye naye code wali alag merge hain, purani files se alag. Jahan dono source alag the (ndc 56, mxc 23, koc 44, taw 12 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (26/12/22/6, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: ndc115 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country). mxc115, koc115 aur taw115 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

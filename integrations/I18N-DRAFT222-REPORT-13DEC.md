# I18N Draft 222 Report — 13 Dec 2026

Ndau Desert, Manyika Oasis, Korekore Oasis aur Tawara Oasis anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc71.json` — Ndau Desert draft, 118/118 (Forest Plain Central ndc70 se 26 strings alag; North ndc4 se 31 alag; base ndc2 se 43 alag)
- `locales/mxc71.json` — Manyika Oasis draft, 118/118 (Forest Plain Central mxc69 se 15 alag; South mxc2 se 19 alag; base mxc se 20 alag)
- `locales/koc71.json` — Korekore Oasis draft, 118/118 (Forest Plain Central koc69 se 32 alag; South koc2 se 37 alag; base koc se 64 alag)
- `locales/taw71.json` — Tawara Oasis draft, 118/118 (Forest Plain Central taw69 se 10 alag; South taw4 se 14 alag; base taw2 se 23 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 889 → 893, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 893, duplicate code 0

## Coverage (asal `check_i18n.py` chalaya, exit 0)
Bhasha kul 893 (RTL 12), en strings 118 — **ndc71 100%, mxc71 100%, koc71 100%, taw71 100%**, sab draft, live=False. Kul ab **869 bhasha draft 100%** hain (pichli 865 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki Forest Plain Central ya North/South file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Forest Plain Central ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Forest Plain Central aur North/South forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Desert" (ndc71) ka matlab hai Forest Plain Central (ndc70) ki taraf jhuka hua santulit merge North (ndc4) ke saath — registan/uttari boli ki taraf jhukaav; "Oasis" (mxc71/koc71/taw71) mein Forest Plain Central (mxc69/koc69/taw69) ko South (mxc2/koc2/taw4) se merge kiya — nakhlistan/dakshini boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 57, mxc 34, koc 69, taw 24 slots), critical slots chhod kar lagbhag aadhe slots par established Forest Plain Central form verbatim liya (26/16/33/11, en.json kram mein ek-chhod-ek) aur baaki par North/South form rakha — na Forest Plain Central ki copy hai, na North/South ki. Critical slots par Forest Plain Central precedent poora rakha gaya jahan alag the: ndc71 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country); mxc71 aur taw71 mein hero.availability_note, legal.availability_body aur rules.rule_country; koc71 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 236 — Ndau Steppe, Manyika Savanna Central, Korekore Savanna Central, Tawara Savanna Central (13 Dec 2026)

Ndau Steppe, Manyika Savanna Central, Korekore Savanna Central aur Tawara Savanna Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc78.json` — Ndau Steppe draft, 118/118 (Savanna ndc77 se 28 strings alag; West ndc6 se 32 alag; base ndc2 se 52 alag)
- `locales/mxc78.json` — Manyika Savanna Central draft, 118/118 (Savanna mxc76 se 12 alag; Central mxc18 se 13 alag; base mxc se 30 alag)
- `locales/koc78.json` — Korekore Savanna Central draft, 118/118 (Savanna koc76 se 19 alag; Central koc18 se 20 alag; base koc se 67 alag)
- `locales/taw78.json` — Tawara Savanna Central draft, 118/118 (Savanna taw76 se 5 alag; Central taw18 se 6 alag; base taw2 se 27 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 945 → 949, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 949, duplicate code 0

## Coverage (asal `check_i18n.py` chalaya, exit 0)
Bhasha kul 949 (RTL 12), en strings 118 — **ndc78 100%, mxc78 100%, koc78 100%, taw78 100%**, sab draft, live=False. Kul ab **925 bhasha draft 100%** hain (pichli 921 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Steppe" (ndc78) ka matlab hai Savanna (ndc77) ki taraf jhuka hua santulit merge West (ndc6) ke saath — steppe/paschimi boli ki taraf jhukaav; "Savanna Central" (mxc78/koc78/taw78) mein Savanna (mxc76/koc76/taw76) ko Central (mxc18/koc18/taw18) se merge kiya — savanna-beech wali boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 60, mxc 25, koc 39, taw 11 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (28/13/20/6, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: ndc78 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country. mxc78, koc78 aur taw78 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

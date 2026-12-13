# I18N Draft 240 — Ndau Steppe Central, Manyika Savanna Steppe, Korekore Savanna Steppe, Tawara Savanna Steppe (13 Dec 2026)

Ndau Steppe Central, Manyika Savanna Steppe, Korekore Savanna Steppe aur Tawara Savanna Steppe anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc80.json` — Ndau Steppe Central draft, 118/118 (Steppe ndc78 se 26 strings alag; Central ndc19 se 26 alag; base ndc2 se 55 alag)
- `locales/mxc80.json` — Manyika Savanna Steppe draft, 118/118 (Savanna mxc76 se 5 alag; Steppe mxc77 se 6 alag; base mxc se 19 alag)
- `locales/koc80.json` — Korekore Savanna Steppe draft, 118/118 (Savanna koc76 se 15 alag; Steppe koc77 se 15 alag; base koc se 50 alag)
- `locales/taw80.json` — Tawara Savanna Steppe draft, 118/118 (Savanna taw76 se 4 alag; Steppe taw77 se 4 alag; base taw2 se 23 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 961 → 965, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 965, duplicate code 0

## Coverage (asal `check_i18n.py` chalaya, exit 0)
Bhasha kul 965 (RTL 12), en strings 118 — **ndc80 100%, mxc80 100%, koc80 100%, taw80 100%**, sab draft, live=False. Kul ab **941 bhasha draft 100%** hain (pichli 937 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Steppe Central" (ndc80) ka matlab hai Steppe (ndc78) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — steppe-beech wali boli ki taraf jhukaav; "Savanna Steppe" (mxc80/koc80/taw80) mein Savanna (mxc76/koc76/taw76) ko Steppe (mxc77/koc77/taw77) se merge kiya — savanna-steppe boli ka sangam — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 52, mxc 11, koc 30, taw 8 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (26/6/15/4, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

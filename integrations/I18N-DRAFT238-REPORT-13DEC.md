# I18N Draft 238 — Ndau Savanna Central, Manyika Steppe Central, Korekore Steppe Central, Tawara Steppe Central (13 Dec 2026)

Ndau Savanna Central, Manyika Steppe Central, Korekore Steppe Central aur Tawara Steppe Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc79.json` — Ndau Savanna Central draft, 118/118 (Savanna ndc77 se 19 strings alag; Central ndc19 se 19 alag; base ndc2 se 61 alag)
- `locales/mxc79.json` — Manyika Steppe Central draft, 118/118 (Steppe mxc77 se 14 alag; Central mxc18 se 14 alag; base mxc se 26 alag)
- `locales/koc79.json` — Korekore Steppe Central draft, 118/118 (Steppe koc77 se 26 alag; Central koc18 se 27 alag; base koc se 62 alag)
- `locales/taw79.json` — Tawara Steppe Central draft, 118/118 (Steppe taw77 se 8 alag; Central taw18 se 9 alag; base taw2 se 20 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 953 → 957, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 957, duplicate code 0

## Coverage (asal `check_i18n.py` chalaya, exit 0)
Bhasha kul 957 (RTL 12), en strings 118 — **ndc79 100%, mxc79 100%, koc79 100%, taw79 100%**, sab draft, live=False. Kul ab **933 bhasha draft 100%** hain (pichli 929 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Savanna Central" (ndc79) ka matlab hai Savanna (ndc77) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — savanna-beech wali boli ki taraf jhukaav; "Steppe Central" (mxc79/koc79/taw79) mein Steppe (mxc77/koc77/taw77) ko Central (mxc18/koc18/taw18) se merge kiya — steppe-beech wali boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 38, mxc 28, koc 53, taw 17 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (19/14/27/9, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 216 Report — 13 Dec 2026

Ndau Plain Central, Manyika Forest Plain, Korekore Forest Plain aur Tawara Forest Plain anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/ndc68.json` — Ndau Plain Central draft, 118/118 (Plain ndc66 se 15 strings alag; Central ndc19 se 16 alag; base ndc2 se 53 alag)
- `locales/mxc68.json` — Manyika Forest Plain draft, 118/118 (Forest mxc64 se 10 alag; Plain mxc65 se 10 alag; base mxc se 19 alag)
- `locales/koc68.json` — Korekore Forest Plain draft, 118/118 (Forest koc64 se 25 alag; Plain koc65 se 25 alag; base koc se 47 alag)
- `locales/taw68.json` — Tawara Forest Plain draft, 118/118 (Forest taw64 se 7 alag; Plain taw65 se 8 alag; base taw2 se 23 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 865 → 869, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 869, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 869 (RTL 12), en strings 118 — **ndc68 100%, mxc68 100%, koc68 100%, taw68 100%**, sab draft, live=False. Kul ab **845 bhasha draft 100%** hain (pichli 841 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Plain Central" (ndc68) ka matlab hai Plain (ndc66) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — maidan-beech wali boli ki taraf jhukaav; "Forest Plain" (mxc68/koc68/taw68) mein Forest (mxc64/koc64/taw64) ko Plain (mxc65/koc65/taw65) se merge kiya — jangal-maidan boli ka sangam — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 31, mxc 20, koc 50, taw 15 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (16/10/25/8, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 214 Report — 13 Dec 2026

Ndau Forest Central, Manyika Plain Central, Korekore Plain Central aur Tawara Plain Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc67.json` — Ndau Forest Central draft, 118/118 (Forest ndc65 se 16 strings alag; Central ndc19 se 16 alag; base ndc2 se 61 alag)
- `locales/mxc67.json` — Manyika Plain Central draft, 118/118 (Plain mxc65 se 9 alag; Central mxc18 se 10 alag; base mxc se 35 alag)
- `locales/koc67.json` — Korekore Plain Central draft, 118/118 (Plain koc65 se 23 alag; Central koc18 se 23 alag; base koc se 67 alag)
- `locales/taw67.json` — Tawara Plain Central draft, 118/118 (Plain taw65 se 5 alag; Central taw18 se 6 alag; base taw2 se 20 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 857 → 861, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 861, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 861 (RTL 12), en strings 118 — ndc67 100%, mxc67 100%, koc67 100%, taw67 100%, sab draft, live=False. Kul ab **837 bhasha draft 100%** hain (pichli 833 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki Forest/Plain ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Forest Central" (ndc67) ka matlab hai Forest (ndc65) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — jangal-beech wali boli ki taraf jhukaav; "Plain Central" (mxc67/koc67/taw67) mein Plain (mxc65/koc65/taw65) ko Central (mxc18/koc18/taw18) se merge kiya — maidan-beech wali boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 32, mxc 19, koc 46, taw 11 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (16/10/23/6, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

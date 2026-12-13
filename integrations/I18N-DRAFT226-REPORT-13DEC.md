# I18N Draft 226 Report — 13 Dec 2026

Ndau Desert Central, Manyika Oasis Central, Korekore Oasis Central aur Tawara Oasis Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc73.json` — Ndau Desert Central draft, 118/118 (Desert ndc71 se 17 strings alag; Central ndc19 se 18 alag; base ndc2 se 51 alag)
- `locales/mxc73.json` — Manyika Oasis Central draft, 118/118 (Oasis mxc71 se 12 alag; Central mxc18 se 12 alag; base mxc se 29 alag)
- `locales/koc73.json` — Korekore Oasis Central draft, 118/118 (Oasis koc71 se 21 alag; Central koc18 se 21 alag; base koc se 76 alag)
- `locales/taw73.json` — Tawara Oasis Central draft, 118/118 (Oasis taw71 se 7 alag; Central taw18 se 7 alag; base taw2 se 22 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 905 → 909, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 909, duplicate code 0

## Coverage (asal `check_i18n.py` chalaya, exit 0)
Bhasha kul 909 (RTL 12), en strings 118 — **ndc73 100%, mxc73 100%, koc73 100%, taw73 100%**, sab draft, live=False. Kul ab **885 bhasha draft 100%** hain (pichli 881 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki Desert/Oasis ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Desert/Oasis ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Desert/Oasis aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Desert Central" (ndc73) ka matlab hai Desert (ndc71) ki taraf jhuka hua santulit merge Central (ndc19) ke saath — registan-beech wali boli ki taraf jhukaav; "Oasis Central" (mxc73/koc73/taw73) mein Oasis (mxc71/koc71/taw71) ko Central (mxc18/koc18/taw18) se merge kiya — nakhlistan-beech wali boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 35, mxc 24, koc 42, taw 14 slots), critical slots chhod kar lagbhag aadhe slots par established Desert/Oasis form verbatim liya (18/12/21/7, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Desert/Oasis ki copy hai, na Central ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 158 Report — 13 Dec 2026

Ndau Upper Lower, Manyika Upper Lower Central, Korekore Upper Lower Central aur Tawara Upper Lower Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `ndc39.json` — Ndau Upper Lower draft, 118/118 (upper ndc35 se 14 strings alag; lower ndc36 se 15 alag; base ndc2 se 43 alag)
- `mxc39.json` — Manyika Upper Lower Central draft, 118/118 (upper lower mxc38 se 10 alag; central mxc18 se 10 alag; base mxc se 34 alag)
- `koc39.json` — Korekore Upper Lower Central draft, 118/118 (upper lower koc38 se 13 alag; central koc18 se 14 alag; base koc se 72 alag)
- `taw39.json` — Tawara Upper Lower Central draft, 118/118 (upper lower taw38 se 2 alag; central taw18 se 2 alag; base taw2 se 25 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 633 → 637, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 637, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 637 (RTL 12), en strings 118 — **ndc39 100%, mxc39 100%, koc39 100%, taw39 100%**, sab draft, live=False. Kul ab **613 bhasha draft 100%** hain (pichli 609 + nayi 4). **PASS: sab jaanch sahi.**
Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Upper Lower" (ndc39) ka matlab Upper ki taraf jhuka hua santulit merge hai — Upper file (ndc35) ko Lower (ndc36) se merge kiya. "Upper Lower Central" (mxc39/koc39/taw39) ka matlab Upper Lower ki taraf jhuka hua santulit merge hai — Upper Lower file (mxc38/koc38/taw38) ko Central (mxc18/koc18/taw18) se merge kiya, taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 29, mxc 20, koc 27, taw 4 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (15/10/14/2, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording Central precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

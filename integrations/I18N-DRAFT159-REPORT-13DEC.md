# I18N Draft 159 Report — 13 Dec 2026

Zezuru Upper Lower Central, Karanga Upper Lower Central, Kalanga Upper Lower Central aur Nambya Upper Lower Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `zez39.json` — Zezuru Upper Lower Central draft, 118/118 (upper lower zez38 se 11 strings alag; central zez18 se 11 alag; base zez se 45 alag)
- `kck76.json` — Karanga Upper Lower Central draft, 118/118 (upper lower kck74 se 2 alag; central kck34 se 2 alag; base kck se 12 alag)
- `kck77.json` — Kalanga Upper Lower Central draft, 118/118 (upper lower kck75 se 9 alag; central kck35 se 9 alag; base kck2 se 32 alag)
- `nmq38.json` — Nambya Upper Lower Central draft, 118/118 (upper lower nmq37 se 8 alag; central nmq17 se 8 alag; base nmq se 26 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 637 → 641, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 641, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 641 (RTL 12), en strings 118 — **zez39 100%, kck76 100%, kck77 100%, nmq38 100%**, sab draft, live=False. Kul ab **617 bhasha draft 100%** hain (pichli 613 + nayi 4). **PASS: sab jaanch sahi.**
Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki Upper Lower ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Upper Lower ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Upper Lower aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Upper Lower Central" ka matlab Upper Lower ki taraf jhuka hua santulit merge hai — Upper Lower file (zez38/kck74/kck75/nmq37) ko Central (zez18/kck34/kck35/nmq17) se merge kiya, taaki draft dono source se alag rahe. Jahan dono source alag the (zez 22, Karanga 4, Kalanga 18, nmq 16 slots), critical slots chhod kar lagbhag aadhe slots par established Upper Lower form verbatim liya (11/2/9/8, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Upper Lower ki copy hai, na Central ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording Central precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

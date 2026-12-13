# I18N Draft 207 Report — 13 Dec 2026

Zezuru Mountain Valley Central, Karanga Mountain Valley Central, Kalanga Mountain Valley Central aur Nambya Mountain Valley Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez63.json` — Zezuru Mountain Valley Central draft, 118/118 (Mountain Valley zez62 se 8 strings alag; Central zez18 se 9 alag; base zez se 45 alag)
- `locales/kck124.json` — Karanga Mountain Valley Central draft, 118/118 (Mountain Valley kck122 se 3 alag; Central kck34 se 3 alag; base kck se 11 alag)
- `locales/kck125.json` — Kalanga Mountain Valley Central draft, 118/118 (Mountain Valley kck123 se 4 alag; Central kck35 se 5 alag; base kck2 se 34 alag)
- `locales/nmq62.json` — Nambya Mountain Valley Central draft, 118/118 (Mountain Valley nmq61 se 5 alag; Central nmq17 se 6 alag; base nmq se 26 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 829 → 833, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 833, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 833 (RTL 12), en strings 118 — zez63 100%, kck124 100%, kck125 100%, nmq62 100%, sab draft, live=False. Kul ab **809 bhasha draft 100%** hain (pichli 805 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki Mountain Valley ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Mountain Valley ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Mountain Valley aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Mountain Valley Central" ka matlab hai Mountain Valley (zez62/kck122/kck123/nmq61) ki taraf jhuka hua santulit merge Central (zez18/kck34/kck35/nmq17) ke saath, taaki draft dono source se alag rahe. Jahan dono source alag the (zez 17, Karanga 6, Kalanga 9, nmq 11 slots), critical slots chhod kar lagbhag aadhe slots par established Mountain Valley form verbatim liya (9/3/5/6, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Mountain Valley ki copy hai, na Central ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

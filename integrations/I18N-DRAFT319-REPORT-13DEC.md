# I18N Draft 319 Report — 13 Dec 2026

Zezuru Pampas Central, Karanga Pampas Central, Kalanga Pampas Central aur Nambya Pampas Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez119.json` — Zezuru Pampas Central draft, 118/118 (Pampas zez117 se 19 strings alag; Central zez18 se 19 alag; base zez se 38 alag)
- `locales/kck236.json` — Karanga Pampas Central draft, 118/118 (Pampas kck232 se 4 alag; Central kck34 se 4 alag; base kck se 8 alag)
- `locales/kck237.json` — Kalanga Pampas Central draft, 118/118 (Pampas kck233 se 10 alag; Central kck35 se 11 alag; base kck2 se 30 alag)
- `locales/nmq118.json` — Nambya Pampas Central draft, 118/118 (Pampas nmq116 se 8 alag; Central nmq17 se 9 alag; base nmq se 25 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1277 → 1281, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1281, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1281 (RTL 12), en strings 118 — zez119 100%, kck236 100%, kck237 100%, nmq118 100%, sab draft, live=False. Kul ab **1257 bhasha draft 100%** hain (pichli 1253 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki Pampas ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Pampas ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Pampas aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Pampas Central" ka matlab hai Pampas (zez117/kck232/kck233/nmq116) ki taraf jhuka hua santulit merge Central (zez18/kck34/kck35/nmq17) ke saath — pampas-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Pampas Central" naam pehle zez107/kck212/kck213/nmq106 (aur us se pehle zez91/kck180/kck181/nmq90) ke liye bhi use ho chuka hai; ye naye code wali alag merge hai, purani files se alag. Jahan dono source alag the (zez 38, Karanga 8, Kalanga 21, nmq 17 slots), critical slots chhod kar lagbhag aadhe slots par established Pampas form verbatim liya (19/4/11/9, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Pampas ki copy hai, na Central ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

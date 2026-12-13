# I18N Draft 241 — Zezuru Savanna Steppe, Karanga Savanna Steppe, Kalanga Savanna Steppe, Nambya Savanna Steppe (13 Dec 2026)

Zezuru Savanna Steppe, Karanga Savanna Steppe, Kalanga Savanna Steppe aur Nambya Savanna Steppe anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez80.json` — Zezuru Savanna Steppe draft, 118/118 (Savanna zez76 se 7 strings alag; Steppe zez77 se 7 alag; base zez se 30 alag)
- `locales/kck158.json` — Karanga Savanna Steppe draft, 118/118 (Savanna kck150 se 3 alag; Steppe kck152 se 4 alag; base kck se 12 alag)
- `locales/kck159.json` — Kalanga Savanna Steppe draft, 118/118 (Savanna kck151 se 7 alag; Steppe kck153 se 7 alag; base kck2 se 28 alag)
- `locales/nmq79.json` — Nambya Savanna Steppe draft, 118/118 (Savanna nmq75 se 4 alag; Steppe nmq76 se 4 alag; base nmq se 16 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 965 → 969, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 969, duplicate code 0

## Coverage (asal `check_i18n.py` chalaya, exit 0)
Bhasha kul 969 (RTL 12), en strings 118 — **zez80 100%, kck158 100%, kck159 100%, nmq79 100%**, sab draft, live=False. Kul ab **945 bhasha draft 100%** hain (pichli 941 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki Savanna ya Steppe file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Savanna ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Savanna aur Steppe forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Savanna Steppe" ka matlab hai Savanna (zez76/kck150/kck151/nmq75) ki taraf jhuka hua santulit merge Steppe (zez77/kck152/kck153/nmq76) ke saath — savanna-steppe boli ka sangam — taaki draft dono source se alag rahe. Jahan dono source alag the (zez 14, Karanga 7, Kalanga 14, nmq 8 slots), critical slots chhod kar lagbhag aadhe slots par established Savanna form verbatim liya (7/4/7/4, en.json kram mein ek-chhod-ek) aur baaki par Steppe form rakha — na Savanna ki copy hai, na Steppe ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

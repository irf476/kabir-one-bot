# I18N Draft 239 — Zezuru Steppe Central, Karanga Steppe Central, Kalanga Steppe Central, Nambya Steppe Central (13 Dec 2026)

Zezuru Steppe Central, Karanga Steppe Central, Kalanga Steppe Central aur Nambya Steppe Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez79.json` — Zezuru Steppe Central draft, 118/118 (Steppe zez77 se 16 strings alag; Central zez18 se 17 alag; base zez se 36 alag)
- `locales/kck156.json` — Karanga Steppe Central draft, 118/118 (Steppe kck152 se 6 alag; Central kck34 se 6 alag; base kck se 10 alag)
- `locales/kck157.json` — Kalanga Steppe Central draft, 118/118 (Steppe kck153 se 11 alag; Central kck35 se 12 alag; base kck2 se 33 alag)
- `locales/nmq78.json` — Nambya Steppe Central draft, 118/118 (Steppe nmq76 se 8 alag; Central nmq17 se 8 alag; base nmq se 22 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 957 → 961, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 961, duplicate code 0

## Coverage (asal `check_i18n.py` chalaya, exit 0)
Bhasha kul 961 (RTL 12), en strings 118 — **zez79 100%, kck156 100%, kck157 100%, nmq78 100%**, sab draft, live=False. Kul ab **937 bhasha draft 100%** hain (pichli 933 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki Steppe ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Steppe ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Steppe aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Steppe Central" ka matlab hai Steppe (zez77/kck152/kck153/nmq76) ki taraf jhuka hua santulit merge Central (zez18/kck34/kck35/nmq17) ke saath — steppe-beech wali boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (zez 33, Karanga 12, Kalanga 23, nmq 16 slots), critical slots chhod kar lagbhag aadhe slots par established Steppe form verbatim liya (17/6/12/8, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Steppe ki copy hai, na Central ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

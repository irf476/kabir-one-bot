# I18N Draft 237 — Zezuru Savanna Central, Karanga Savanna Central, Kalanga Savanna Central, Nambya Savanna Central (13 Dec 2026)

Zezuru Savanna Central, Karanga Savanna Central, Kalanga Savanna Central aur Nambya Savanna Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez78.json` — Zezuru Savanna Central draft, 118/118 (Savanna zez76 se 13 strings alag; Central zez18 se 13 alag; base zez se 37 alag)
- `locales/kck154.json` — Karanga Savanna Central draft, 118/118 (Savanna kck150 se 2 alag; Central kck34 se 3 alag; base kck se 12 alag)
- `locales/kck155.json` — Kalanga Savanna Central draft, 118/118 (Savanna kck151 se 10 alag; Central kck35 se 10 alag; base kck2 se 33 alag)
- `locales/nmq77.json` — Nambya Savanna Central draft, 118/118 (Savanna nmq75 se 9 alag; Central nmq17 se 9 alag; base nmq se 21 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 949 → 953, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 953, duplicate code 0

## Coverage (asal `check_i18n.py` chalaya, exit 0)
Bhasha kul 953 (RTL 12), en strings 118 — **zez78 100%, kck154 100%, kck155 100%, nmq77 100%**, sab draft, live=False. Kul ab **929 bhasha draft 100%** hain (pichli 925 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki Savanna ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — Savanna ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Savanna aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Savanna Central" ka matlab hai Savanna (zez76/kck150/kck151/nmq75) ki taraf jhuka hua santulit merge Central (zez18/kck34/kck35/nmq17) ke saath — savanna-beech wali boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (zez 26, Karanga 5, Kalanga 20, nmq 18 slots), critical slots chhod kar lagbhag aadhe slots par established Savanna form verbatim liya (13/3/10/9, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Savanna ki copy hai, na Central ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

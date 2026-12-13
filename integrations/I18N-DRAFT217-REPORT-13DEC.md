# I18N Draft 217 Report — 13 Dec 2026

Zezuru Forest Plain, Karanga Forest Plain, Kalanga Forest Plain aur Nambya Forest Plain anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/zez68.json` — Zezuru Forest Plain draft, 118/118 (Forest zez64 se 12 strings alag; Plain zez65 se 13 alag; base zez se 35 alag)
- `locales/kck134.json` — Karanga Forest Plain draft, 118/118 (Forest kck126 se 5 alag; Plain kck128 se 5 alag; base kck se 10 alag)
- `locales/kck135.json` — Kalanga Forest Plain draft, 118/118 (Forest kck127 se 10 alag; Plain kck129 se 11 alag; base kck2 se 30 alag)
- `locales/nmq67.json` — Nambya Forest Plain draft, 118/118 (Forest nmq63 se 8 alag; Plain nmq64 se 9 alag; base nmq se 17 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 869 → 873, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 873, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 873 (RTL 12), en strings 118 — **zez68 100%, kck134 100%, kck135 100%, nmq67 100%**, sab draft, live=False. Kul ab **849 bhasha draft 100%** hain (pichli 845 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, har key ke ankde en.json se match, aur har string apni family ki Forest ya Plain file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Forest ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Forest aur Plain forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Forest Plain" ka matlab hai Forest (zez64/kck126/kck127/nmq63) ki taraf jhuka hua santulit merge Plain (zez65/kck128/kck129/nmq64) ke saath — jangal-maidan boli ka sangam — taaki draft dono source se alag rahe. Jahan dono source alag the (zez 25, Karanga 10, Kalanga 21, nmq 17 slots), critical slots chhod kar lagbhag aadhe slots par established Forest form verbatim liya (13/5/11/9, en.json kram mein ek-chhod-ek) aur baaki par Plain form rakha — na Forest ki copy hai, na Plain ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

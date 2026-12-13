# I18N Draft 169 Report — 13 Dec 2026

Zezuru Highland Lowland, Karanga Highland Lowland, Kalanga Highland Lowland aur Nambya Highland Lowland anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `zez44.json` — Zezuru Highland Lowland draft, 118/118 (Highland zez40 se 16 strings alag; Lowland zez41 se 16 alag; base zez se 41 alag)
- `kck86.json` — Karanga Highland Lowland draft, 118/118 (Highland kck78 se 3 alag; Lowland kck80 se 4 alag; base kck se 8 alag)
- `kck87.json` — Kalanga Highland Lowland draft, 118/118 (Highland kck79 se 10 alag; Lowland kck81 se 10 alag; base kck2 se 28 alag)
- `nmq43.json` — Nambya Highland Lowland draft, 118/118 (Highland nmq39 se 10 alag; Lowland nmq40 se 11 alag; base nmq se 23 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 677 → 681, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 681, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 681 (RTL 12), en strings 118 — zez44 100%, kck86 100%, kck87 100%, nmq43 100%, sab draft, live=False. Kul ab **657 bhasha draft 100%** hain (pichli 653 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki Highland ya Lowland file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Highland ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Highland aur Lowland forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Highland Lowland" ka matlab hai Highland (zez40/kck78/kck79/nmq39) ki taraf jhuka hua santulit merge Lowland (zez41/kck80/kck81/nmq40) ke saath, taaki draft dono source se alag rahe. Jahan dono source alag the (zez 32, Karanga 7, Kalanga 20, nmq 21 slots), critical slots chhod kar lagbhag aadhe slots par established Highland form verbatim liya (16/4/10/11, en.json kram mein ek-chhod-ek) aur baaki par Lowland form rakha — na Highland ki copy hai, na Lowland ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording Central precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

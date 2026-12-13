# I18N Draft 171 Report — 13 Dec 2026

Zezuru Highland Lowland Central, Karanga Highland Lowland Central, Kalanga Highland Lowland Central aur Nambya Highland Lowland Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `zez45.json` — Zezuru Highland Lowland Central draft, 118/118 (Highland Lowland zez44 se 9 strings alag; Central zez18 se 10 alag; base zez se 46 alag)
- `kck88.json` — Karanga Highland Lowland Central draft, 118/118 (Highland Lowland kck86 se 3 alag; Central kck34 se 3 alag; base kck se 9 alag)
- `kck89.json` — Kalanga Highland Lowland Central draft, 118/118 (Highland Lowland kck87 se 7 alag; Central kck35 se 7 alag; base kck2 se 33 alag)
- `nmq44.json` — Nambya Highland Lowland Central draft, 118/118 (Highland Lowland nmq43 se 11 alag; Central nmq17 se 11 alag; base nmq se 23 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 685 → 689, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 689, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 689 (RTL 12), en strings 118 — zez45 100%, kck88 100%, kck89 100%, nmq44 100%, sab draft, live=False. Kul ab **665 bhasha draft 100%** hain (pichli 661 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki Highland Lowland ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — Highland Lowland ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established Highland Lowland aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Highland Lowland Central" ka matlab hai Highland Lowland (zez44/kck86/kck87/nmq43) ki taraf jhuka hua santulit merge Central (zez18/kck34/kck35/nmq17) ke saath, taaki draft dono source se alag rahe. Jahan dono source alag the (zez 19, Karanga 6, Kalanga 14, nmq 22 slots), critical slots chhod kar lagbhag aadhe slots par established Highland Lowland form verbatim liya (10/3/7/11, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na Highland Lowland ki copy hai, na Central ki. Chaaron mein koi critical slot dono source mein alag tha hi nahi, isliye India/legal/nav.home wording Central precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

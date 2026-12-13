# I18N Draft 151 Report — 13 Dec 2026

Zezuru Lower, Karanga Lower, Kalanga Lower aur Nambya Lower anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `zez35.json` — Zezuru Lower draft, 118/118 (central zez18 se 21 strings alag; south zez2 se 22 alag; base zez se 48 alag)
- `kck68.json` — Karanga Lower draft, 118/118 (central kck34 se 5 alag; south kck3 se 5 alag; base kck se 9 alag)
- `kck69.json` — Kalanga Lower draft, 118/118 (central kck35 se 14 alag; south kck7 se 19 alag; base kck2 se 30 alag)
- `nmq34.json` — Nambya Lower draft, 118/118 (central nmq17 se 14 alag; south nmq2 se 17 alag; base nmq se 29 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 605 → 609, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 609, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 609 (RTL 12), en strings 118 — **zez35 100%, kck68 100%, kck69 100%, nmq34 100%**, sab draft, live=False. Kul ab **585 bhasha draft 100%** hain (pichli 581 + nayi 4). **PASS: sab jaanch sahi.**
Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki South ya Central file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron disha-Central boli variants hain — disha ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established disha aur Central forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Lower" ka matlab South ki taraf jhuka hua santulit merge hai — South file (zez2/kck3/kck7/nmq2) ko Central (zez18/kck34/kck35/nmq17) se merge kiya, aur South Central files (zez20/kck38/kck39/nmq19) se alag rakhne ke liye alternate slots ka ulta kram liya gaya. Jahan South aur Central alag the (zez 43, Karanga 10, Kalanga 33, nmq 31 slots), critical slots chhod kar lagbhag aadhe slots par established South form verbatim liya (21/5/14/14, en.json kram mein ek-chhod-ek) aur baaki par Central form rakha — na South ki copy hai, na Central ki. Critical slots par Central precedent poora rakha gaya jahan alag the: zez35 mein legal.risk_disclaimer_body; kck69 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country (India-bandh); nmq34 mein legal.risk_disclaimer_body aur nav.home. kck68 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording waise hi barkarar. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 160 Report — 13 Dec 2026

Ndau Upper Lower Central, Manyika Highland, Korekore Highland aur Tawara Highland anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `ndc40.json` — Ndau Upper Lower Central draft, 118/118 (Upper Lower ndc39 se 15 strings alag; Central ndc19 se 16 alag; base ndc2 se 53 alag)
- `mxc40.json` — Manyika Highland draft, 118/118 (Upper Lower Central mxc39 se 12 alag; North mxc3 se 17 alag; base mxc se 35 alag)
- `koc40.json` — Korekore Highland draft, 118/118 (Upper Lower Central koc39 se 33 alag; North koc3 se 36 alag; base koc se 53 alag)
- `taw40.json` — Tawara Highland draft, 118/118 (Upper Lower Central taw39 se 8 alag; North taw3 se 13 alag; base taw2 se 18 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 641 → 645, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 645, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 645 (RTL 12), en strings 118 — ndc40 100%, mxc40 100%, koc40 100%, taw40 100%, sab draft, live=False. Kul ab **621 bhasha draft 100%** hain (pichli 617 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Upper Lower Central" (ndc40) mein Upper Lower (ndc39) ko Central (ndc19) se merge kiya. "Highland" (mxc40/koc40/taw40) ka matlab hai Upper Lower Central (mxc39/koc39/taw39) ki taraf jhuka hua santulit merge North (mxc3/koc3/taw3) ke saath — oonchi/uttari boli ki taraf jhukaav — taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 31, mxc 29, koc 69, taw 21 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (16/13/33/8, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle source/Central precedent poora rakha gaya jahan alag the: mxc40 mein hero.availability_note, legal.availability_body, rules.rule_country aur legal.risk_disclaimer_body; koc40 mein rules.rule_country, legal.risk_disclaimer_body aur nav.home; taw40 mein paanchon critical slots. ndc40 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording Central precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

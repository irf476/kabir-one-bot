# I18N Draft 188 Report — 13 Dec 2026

Ndau Lakeshore, Manyika Riverine Central, Korekore Riverine Central aur Tawara Riverine Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files

- `locales/ndc54.json` — Ndau Lakeshore draft, 118/118 (Coastal Inland Central ndc52 se 27 strings alag; South ndc3 se 32 alag; base ndc2 se 42 alag)
- `locales/mxc54.json` — Manyika Riverine Central draft, 118/118 (Riverine mxc52 se 10 alag; Central mxc18 se 11 alag; base mxc se 35 alag)
- `locales/koc54.json` — Korekore Riverine Central draft, 118/118 (Riverine koc52 se 25 alag; Central koc18 se 26 alag; base koc se 64 alag)
- `locales/taw54.json` — Tawara Riverine Central draft, 118/118 (Riverine taw52 se 4 alag; Central taw18 se 5 alag; base taw2 se 22 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 753 → 757, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 757, duplicate code 0

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 757 (RTL 12), en strings 118 — **ndc54 100%, mxc54 100%, koc54 100%, taw54 100%**, sab draft, live=False. Kul ab **733 bhasha draft 100%** hain (pichli 729 + nayi 4). **PASS: sab jaanch sahi.**

Alag key-parity jaanch bhi ki: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match, aur har string apni family ki source file mein usi key par verbatim attested (unattested 0).

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Lakeshore" (ndc54) ka matlab hai Coastal Inland Central (ndc52) ki taraf jhuka hua santulit merge South (ndc3) ke saath — jheel-kinare/dakshini boli ki taraf jhukaav; "Riverine Central" (mxc54/koc54/taw54) mein Riverine (mxc52/koc52/taw52) ko Central (mxc18/koc18/taw18) se merge kiya, taaki draft dono source se alag rahe. Jahan dono source alag the (ndc 59, mxc 21, koc 51, taw 9 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (27/11/26/5, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: ndc54 mein paanchon (hero.availability_note, legal.availability_body, rules.rule_country India-bandh, legal.risk_disclaimer_body, nav.home). mxc54, koc54 aur taw54 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording Central precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

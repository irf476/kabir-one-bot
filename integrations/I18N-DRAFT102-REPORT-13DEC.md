# I18N Draft 102 Report — 13 Dec 2026

Ndau South West East, Manyika North South, Korekore North South aur Tawara North South anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/ndc11.json` — Ndau South West East draft, 118/118 (base ndc2 se 68 strings alag)
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/mxc11.json` — Manyika North South draft, 118/118 (base mxc se 46 strings alag)
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/koc11.json` — Korekore North South draft, 118/118 (base koc se 88 strings alag)
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/taw11.json` — Tawara North South draft, 118/118 (base taw2 se 16 strings alag)
- `~/workspace/goals/kabir-one-bot/files/i18n/languages.json` — chaaron nayi entry jodi (kul suchi 409 → 413, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 413

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 413 (RTL 12), en strings 118 — ndc11 100%, mxc11 100%, koc11 100%, taw11 100%, sab draft, live=False. Kul ab **389 bhasha draft 100%** hain (pichli 385 + nayi 4). **PASS: sab jaanch sahi.**
Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match.

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli variants hain, kareebi base par pehle se established disha-variant forms ka sangam (merge) karke bane draft hain; jhootha native shabd kahin nahi ghada.
- ndc11: South+West (ndc10) + East (ndc5); 10 strings sirf South+West se, 21 sirf East se verbatim, 37 dono taraf badli hui strings mein dono badlav word-level jode (Hapana + mare + yeshe, utaure + ngebesero + metsa, Isusu hatimbopfuurira + mare). Ekmatra same-slot takraav "speak" par western taura/utaure rakha, eastern vereketa nahi liya. East ki ch→c spelling western shabdon par bhi lagayi (cete, haicawaniki, haicimbopfuurira) taaki ek hi orthography rahe.
- mxc11: North (mxc3: -ngo- present, kubwa, watengi) backbone par South (mxc2: senyi, nyamusi, revai) lexical forms; 115/118 strings established files se verbatim, 3 mein dono badlav jode. Takraav dono roop alag strings par baant kar suljhaye: greeting mein sei, headings mein senyi; India clauses mein nyamusi, generic error mein zvino; footer/robot mein revai, rules disclaimer mein taurai.
- koc11: North (koc3) + South (koc2); South-only 41, North-only 26, dono ek jaisa 2, takraav 19 strings. Takraav mein North ko prathmikta di kyunki base koc pehle se North-leaning hai (njodzi/mirayiro/danho/muzana/kunyoresa/purofiti/-ose) — 16 strings mein North form rakha, 3 strings mein alag shabdon ke badlav jode (auth.otp_note, errors.session_expired, pricing.heading).
- taw11: North (taw3) + South (taw4); greeting mein dono jode (Mhoroi, mhoro, makadiiwo), speak slot-wise baanta (Tawurai/tawura North, Taura South robot note mein mutauro wekunyumba ke saath), nav.home = South Kumba jabki North kunyumba mutauro wekunyumba mein barkarar. North se pindai/yenyu/vhurai, South se chidiki aur -ese forms.
Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

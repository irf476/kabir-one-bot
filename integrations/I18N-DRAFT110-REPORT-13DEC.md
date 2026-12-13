# I18N Draft 110 — 13 Dec 2026

Ndau North South East, Manyika North South West, Korekore North South West aur Tawara North South West anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/ndc15.json` — Ndau North South East draft, 118/118 (base ndc2 se 69 strings alag)
- `i18n/locales/mxc15.json` — Manyika North South West draft, 118/118 (base mxc se 52 alag)
- `i18n/locales/koc15.json` — Korekore North South West draft, 118/118 (base koc se 93 alag)
- `i18n/locales/taw15.json` — Tawara North South West draft, 118/118 (base taw2 se 27 alag)
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 441 → 445, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 445

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 445 (RTL 12), en strings 118 — ndc15 100%, mxc15 100%, koc15 100%, taw15 100%, sab draft, live=False. Kul ab **421 bhasha draft 100%** hain (pichli 417 + nayi 4). **PASS: sab jaanch sahi.** Key parity alag jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match.

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli variants hain, kareebi base par pehle se established disha-variant forms ka sangam (merge) karke bane draft hain; jhootha native shabd kahin nahi ghada — ndc15 mein ek-taraf badli strings usi variant se verbatim (North 8, South 2, East 27), do-taraf badli matching pairwise merge se verbatim (ndc12 se 1, ndc7 se 8, ndc8 se 15), teeno taraf badli 8 strings word-by-word jodi (badlav alag shabdon par the); help shabd mein ndc8 precedent se North `rubatsiro` jeeta, East `besero` kahin nahi, composed forms `nemare`, `mare ako eshe / kana eshe`, `anohlala`, `kudai nemutemo/nemarekodhi`, range `15 kusvika 25` waise hi, speak mein East `vereketa` barkarar, West (ndc6) forms bilkul nahi (errors.invalid_input ka ek `zvakare` base ki apni wording hai, note mein saaf); mxc15 mein mxc11 (North+South) par West forms aur mxc8 (North+West) par South distribution — dono raaston ka result bilkul ek nikla; greeting mein `sei` barkarar ("Ndiudzei, ndingakubatsirai sei?"), `senyi` teeno headings mein, `nyamusi` teen India clauses mein aur `zvino` errors mein, `revai` footer/robot note mein aur `taurai` rules.disclaimer mein jabki `tiudzei/ndiudzei` alag slots mein coexist (mxc6 precedent), anovonekwa par North+West composed `angoonekwa/ingoonekwa` (mxc8 precedent), East (mxc4) form koi nahi; koc15 mein ek-direction strings verbatim, North na badle to South+West (koc6) sangam, South na badle to North+West (koc8), West na badle to North+South (koc11); teeno taraf takraav mein South par North priority (njodzi, danho, muzana, kunyoresa, purofiti, `gadzira akaunti` vaka nahi, `zvino` panguva ino nahi) lekin West shabd barkarar (mitemo/mutemo, rubatsiro, choga, kuzvibata, chinangwa, kukara, cherekedza, dzoserwa, -mbofa forms), auth.otp_note teeno ke established tukdon se joda, East (koc4) aur Tonga shabd 0; taw15 mein taw11 (North+South) par taw6 (West) joda, sirf 4 strings par overlap — greeting mein teeno abhivaadan jode ("Mhoroi, mhoro, kwaziwai, makadiiwo? … seiko?" Rahbar greeting barkarar), speak slot-wise baanta (footer/rules North tawurai/tawura, robot note South taura + North mutauro wekunyumba), nav.home = South Kumba jabki kunyumba mutauro wekunyumba mein barkarar, West ke baaki 11 forms seedhe liye (ikozvino hero/legal/rules mein, India naam saaf), East (taw5) signature forms word-level check se 0. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

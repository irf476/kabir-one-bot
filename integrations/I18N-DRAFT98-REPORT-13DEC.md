# I18N Draft 98 — Ndau North West, Manyika South East, Korekore South East, Tawara South East (13 Dec 2026)

Chaaron anuvaad draft poora — chaaron 118/118 string, checker PASS. Koi deploy/LIVE nahi hua.

## Files

- `locales/ndc9.json` — Ndau North West draft, 118/118 (base ndc2 se 54 strings alag)
- `locales/mxc9.json` — Manyika South East draft, 118/118 (base mxc se 16 strings alag)
- `locales/koc9.json` — Korekore South East draft, 118/118 (base koc se 81 strings alag)
- `locales/taw9.json` — Tawara South East draft, 118/118 (base taw2 se 26 strings alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 393 → 397, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 397

## Coverage

Asal `check_i18n.py` chalaya, exit 0: bhasha kul 397 (RTL 12), en strings 118 — ndc9 100%, mxc9 100%, koc9 100%, taw9 100%, sab draft, live=False. Kul ab **373 bhasha draft 100%** hain (pichli 369 + nayi 4). **PASS: sab jaanch sahi.** Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, har key ke ankde en.json se match.

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar.

## Imaandaari note

Ye chaaron boli variants hain, kareebi base par dono dishaon ke pakke maloom boli-shabd/spelling badlav ka sangam (merge) karke bane draft hain; jhootha native shabd kahin nahi ghada — ndc9 mein North nge-→ne-/-betser-→-batsir-/ere→here + West bedzi→chete/reketa→taura/kumuzi→kumba/futi→zvakare/kunyange→kunyangwe/negative a-→ha- (ek hi shabd par koi takraav nahi, 18 strings par dono badlav jod diye), mxc9 mein South senyi/nyamusi/wa- + East kubwa/watengi (3 overlap mein 2 ek jaise, legal.availability_body par nyamusi + kubwa dono jode), koc9 mein South ngozi/mirau/nhanho/mhindu/pazana/kunyorera/rega rega + East betsera/rubetsero/reva/tirevai/vona/zima/yakazima/zosera/zvino/watengi/senyi (ek-shabd takraav par East chuna — dashboard.status_off mein Yakazima, product.withdrawal_title mein East ka poora roop), taw9 mein South mhoro/taura/Kumba + East mwakadii/ndapota/sei/rurimi/rubatsiro (nav.home takraav par South Kumba chuna, East Kumusha nahi). Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

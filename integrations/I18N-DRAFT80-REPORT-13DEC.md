# I18N Draft 80 Report — 13 Dec 2026

Kamanga, Senga (Malawi), Tonga (Zimbabwe) aur Nambya anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/kam2.json` — Kamanga (ChiKamanga) draft, 118/118
- `i18n/locales/sen2.json` — Senga (Malawi) (ChiSenga) draft, 118/118
- `i18n/locales/toi3.json` — Tonga (Zimbabwe) (chiTonga) draft, 118/118
- `i18n/locales/nmq.json` — Nambya (chiNambya) draft, 118/118
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 321 → 325, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 325

## Coverage (asal `check_i18n.py` chalaya, exit 0)
- Bhasha kul 325 (RTL 12), en strings 118
- kam2 100%, sen2 100%, toi3 100%, nmq 100% — sab draft, live=False
- Kul ab **301 bhasha draft 100%** hain (pichli 297 + nayi 4)
- **PASS: sab jaanch sahi**
- Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron low-resource Bantu boliyan hain, kareebi parivaar ke roopon par bane draft hain — Kamanga tum2 base se 7 strings alag (sirf pakki ŵ→b spelling), Senga Malawi nse base se 26 strings alag (maloom Malawi/Tumbuka roop), Tonga Zimbabwe toi base se 35 strings alag (sirf pakki Zimbabwe `ch` spelling), Nambya zez se 57/125 aur kck se 104/125 alag (pakke Nambya shabd: lulimi, imali, lebeleka, ngweno, ndapota, koga, jose). Baaki cognates aur takneeki loanword hain, jhootha native shabd nahi ghada, har file ke `_meta.note` mein native review ki shart saaf hai. Native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

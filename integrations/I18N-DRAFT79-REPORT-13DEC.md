# I18N Draft 79 Report — 13 Dec 2026

Henga, Phoka, Tonga (Malawi) aur Nkhonde anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/hng2.json` — Henga (ChiHenga) draft, 118/118
- `i18n/locales/pho2.json` — Phoka (ChiPhoka) draft, 118/118
- `i18n/locales/toi2.json` — Tonga Malawi (ChiTonga Malawi) draft, 118/118
- `i18n/locales/nyd2.json` — Nkhonde (ChiNkhonde) draft, 118/118
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 317 → 321, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 321

## Coverage (asal check_i18n.py chalaya, exit 0)
- Bhasha kul 321 (RTL 12), en strings 118
- hng2 100%, pho2 100%, toi2 100%, nyd2 100% — sab draft, live=False
- Kul ab **297 bhasha draft 100%** hain (pichli 293 + nayi 4)
- PASS: sab jaanch sahi
- Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh teeno jagah (hero/legal/rules) mein "India" saaf, 4/7/15/25 ankde rules mein maujood

## Niyam barkarar
Vaada/guarantee/tip kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka (hamara nahi), withdrawal band + password/OTP kabhi nahi, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron northern-Malawi Bantu boliyan hain, Tumbuka/Ngonde parivaar ke bahut kareeb. Henga base tum2 se 8 strings alag, Phoka 16 alag, Tonga Malawi tum2 se 40 alag, Nkhonde nyd (Ngonde) se 32 alag — sirf pakke maloom boli-shabd aur spelling badle gaye, baaki cognates aur takneeki loanwords; jhootha native shabd nahi ghada. Har file ke `_meta.note` mein native review ki shart saaf hai. Native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

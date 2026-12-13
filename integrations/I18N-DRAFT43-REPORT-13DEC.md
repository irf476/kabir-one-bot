# I18N Draft 43 — Digo, Duruma, Rabai, Chonyi (13 Dec 2026)

Kabir One Bot i18n kaam continue. Chaaron nayi locale files draft status mein
bani hain, `live_allowed: false`. Koi deploy/LIVE nahi hua.

## Files

- `~/workspace/goals/kabir-one-bot/files/i18n/locales/dig.json` — Digo (Chidigo), 118/118 string
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/dug.json` — Duruma (Chiduruma), 118/118 string
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/sai.json` — Rabai (Chirabai), 118/118 string
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/coh.json` — Chonyi (Chichonyi), 118/118 string
- `~/workspace/goals/kabir-one-bot/files/i18n/languages.json` — chaaron nayi entry jodi
  (suchi mein pehle nahi thi), kul suchi 175 → 179, sab status `draft`,
  `live_allowed: false`, wave 2, direction ltr. `_meta.total_languages` bhi
  asal ginati 179 se milaya gaya.

## Coverage (asal `check_i18n.py` chalaya, exit 0)

- Bhasha kul: 179 (RTL 12), en strings: 118
- dig 100%, dug 100%, sai 100%, coh 100% — sab draft, live=False
- Kul ab **154 bhasha draft 100%** hain (pichli verified 150 + nayi 4)
- **PASS: sab jaanch sahi**
- Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0,
  `{currency}` placeholder barkarar, English se identical sirf `brand.name`

## Niyam barkarar

- Vaada/guarantee/tip kahin nahi — sirf saaf manaahi
- Legal risk disclaimer poora har bhasha mein
- India-bandh hero, legal aur rules — teeno jagah saaf
- Broker licence broker ka hai, hamara nahi — legal hisse mein saaf
- Withdrawal band, password/OTP kabhi nahi maanga jayega
- Risk 4% / objective 7% / capital 15–25% ankde en.json jaise barkarar
- Brand naam "Kabir One Bot" aur Rahbar greeting barkarar
- Chaaron Mijikenda bhashaen hain; har draft apne lehje mein likha hai,
  Giriama (nyf) se hubahu copy nahi — mile hue shabd chhote saajhe label hain

## Dhyaan

Ye chaaron Kenya ke tatiya ilaake ki chhoti Bantu (Mijikenda) bhashaen
hain; draft best-effort hai. Native (mzawa) review aur legal disclaimer
review ke bina koi bhasha live nahi hogi — ye shart har file ke
`_meta.note` mein likhi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi;
agli planned bhashaon ka draft usi kram mein hoga.

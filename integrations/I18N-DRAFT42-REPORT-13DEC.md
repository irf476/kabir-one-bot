# I18N Draft 42 — Pokomo, Taita, Taveta, Giriama (13 Dec 2026)

Kabir One Bot i18n kaam continue. Chaaron nayi locale files draft status mein
bani hain, `live_allowed: false`. Koi deploy/LIVE nahi hua.

## Files

- `~/workspace/goals/kabir-one-bot/files/i18n/locales/pkb.json` — Pokomo (Kipokomo), 118/118 string
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/dav.json` — Taita (Kidawida), 118/118 string
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/tvt.json` — Taveta (Kitaveta), 118/118 string
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/nyf.json` — Giriama (Kigiriama), 118/118 string
- `~/workspace/goals/kabir-one-bot/files/i18n/languages.json` — chaaron nayi entry jodi
  (suchi mein pehle nahi thi), kul suchi 171 → 175, sab status `draft`,
  `live_allowed: false`, wave 2, direction ltr. `_meta.total_languages` bhi
  asal ginati 175 se milaya gaya (pehle 163 likha tha, suchi 171 thi).

## Coverage (asal `check_i18n.py` chalaya, exit 0)

- Bhasha kul: 175 (RTL 12), en strings: 118
- pkb 100%, dav 100%, tvt 100%, nyf 100% — sab draft, live=False
- Kul ab **150 bhasha draft 100%** hain (pichli verified 146 + nayi 4)
- **PASS: sab jaanch sahi**
- Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0,
  `{currency}` placeholder barkarar, English se identical sirf `brand.name`

## Niyam barkarar

- Vaada/guarantee/tip kahin nahi — sirf saaf manaahi (mapato
  hayajahakikishwa / si ahadi / vidokezo nahi)
- Legal risk disclaimer poora har bhasha mein
- India-bandh hero, legal aur rules — teeno jagah saaf
  ("Huduma haipatikani India kwa sasa" aur usi ke barabar har bhasha mein)
- Broker licence broker ka hai, hamara nahi — legal hisse mein saaf
- Withdrawal band, password/OTP kabhi nahi maanga jayega
- Risk 4% / objective 7% / capital 15–25% ankde en.json jaise barkarar
- Brand naam "Kabir One Bot" aur Rahbar greeting barkarar
- Kuch takneeki shabd (akaunti, dashibodi, boti, forex) loanword rakhe hain,
  jaisa Kenya mein aam hai

## Dhyaan

Ye chaaron Kenya ki chhoti Bantu bhashaen hain; draft best-effort hai.
Native (mzawa) review aur legal disclaimer review ke bina koi bhasha
live nahi hogi — ye shart har file ke `_meta.note` mein likhi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi;
agli planned bhashaon ka draft usi kram mein hoga.

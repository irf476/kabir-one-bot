# I18N Draft 45 Report — 13 Dec 2026

## Nayi bhasha draft

- `spy.json` — Sabaot draft, 118/118 strings
- `oki.json` — Ogiek draft, 118/118 strings
- `elo.json` — El Molo draft, 118/118 strings
- `muu.json` — Yaaku draft, 118/118 strings

Locale files: `~/workspace/goals/kabir-one-bot/files/i18n/locales/`

`languages.json` mein chaaron nayi entry jodi gayi: status `draft`, direction `ltr`, `live_allowed: false`, wave 2. Kul bhasha suchi 183 se 187 ho gayi (RTL 12).

## Coverage — asal checker chalaya

`check_i18n.py` exit 0:

- Bhasha kul: 187 (RTL 12)
- English strings: 118
- `spy`: status=draft, coverage=100%, live=False
- `oki`: status=draft, coverage=100%, live=False
- `elo`: status=draft, coverage=100%, live=False
- `muu`: status=draft, coverage=100%, live=False
- Kul 100% coverage wali bhashayein: **162** (pichli 158 + nayi 4)
- **PASS: sab jaanch sahi**

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar.

## Niyam barkarar

Vaada/guarantee/tip kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka (hamara nahi), withdrawal band, password/OTP kabhi nahi, risk 4% / objective 7% / capital 15–25% ankde English master jaise, brand naam aur Rahbar greeting barkarar. Takneeki/vittiya shabd loanword rakhe gaye hain; ye chhoti bhashayein hain, isliye native-speaker review khaas zaroori hai. Koi deploy/LIVE nahi hua.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 58 — Kuria, Simbiti, Zanaki, Ikoma (13 Dec 2026)

## Kya hua
- Chaar nayi locale draft files bani, har ek en.json ke 118/118 string ke saath:
  - `locales/kjt.json` — Kuria (Igikuria), draft, live_allowed false
  - `locales/ssc.json` — Simbiti (Ekisimbiti), draft, live_allowed false
  - `locales/zak.json` — Zanaki (Ikizanaki), draft, live_allowed false
  - `locales/ntk.json` — Ikoma (Ikiikoma), draft, live_allowed false
- `languages.json` mein chaaron nayi entry jodi gayi (wave 3, status draft,
  live_allowed false). Suchi ab 239 bhasha (RTL 12). Note: `_meta.total_languages`
  pehle purana 227 tha jabki asal suchi 235 thi; ab asal ginati 239 se mila diya.

## Jaanch (asal chalayi)
- `check_i18n.py` chalaya, exit 0 — **PASS: sab jaanch sahi**.
- kjt/ssc/zak/ntk: status=draft, coverage=100%, live=False.
- Kul **214 bhasha draft 100%** (pichli 210 + nayi 4).
- Key parity: chaaron 118/118, missing 0, extra 0, khali 0,
  `{currency}` placeholder barkarar.

## Niyam barkarar
- Vaada/guarantee/tip kahin nahi, sirf saaf manaahi.
- Legal risk disclaimer poora anuvaad, chhota nahi.
- India-bandh hero/legal/rules teeno jagah saaf.
- Broker licence broker ka hai, hamara nahi.
- Withdrawal band, password/OTP kabhi nahi maangte.
- Ankde barkarar: risk 4%, objective 7%, capital 15–25%.

## Imaandaari note
Ye chaaron chhoti Mara-region Bantu bhashayein hain; pakke takneeki shabd seemit
hone se draft mein aam Swahili/Bantu loanwords zyada hain (ntk khaaskar).
Native-speaker + legal review ke bina koi bhasha live nahi hogi.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi;
agli planned bhashaon ka draft usi kram mein hoga. Koi deploy/LIVE nahi hua.

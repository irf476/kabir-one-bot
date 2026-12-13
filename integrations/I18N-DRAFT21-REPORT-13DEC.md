# I18N Draft 21 Report — 13 Dec 2026

## Kaam
Albanian (sq), Macedonian (mk), Bosnian (bs) aur Montenegrin (cnr) anuvaad draft, nayi locale files. `cnr` languages.json mein nahi tha, jod diya gaya (kul bhasha suchi 134 → 135).

## Files
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/sq.json` — Albanian draft, 118/118 string
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/mk.json` — Macedonian draft (Cyrillic), 118/118 string
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/bs.json` — Bosnian draft, 118/118 string
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/cnr.json` — Montenegrin draft, 118/118 string
- `~/workspace/goals/kabir-one-bot/files/i18n/languages.json` — sq/mk/bs status planned → draft; cnr nayi entry (Crnogorski, wave 2, draft); sab `live_allowed: false`

## Coverage (asal check_i18n.py chalaya, exit 0)
- Bhasha kul: 135 (RTL 11), en strings: 118
- sq 100%, mk 100%, bs 100%, cnr 100% — sab draft, live=False
- Kul ab **66 bhasha draft 100%** hain (pichli 62 + nayi 4)
- **PASS: sab jaanch sahi**
- Key parity alag jaanch: chaaron 118/118, missing 0, extra 0, empty 0, `{currency}` placeholder barkarar

## Niyam barkarar
- Vaada/guarantee/tip kahin nahi — har disclaimer mein saaf manaahi (sq "nuk janë të garantuara", mk "не се гарантирани", bs "nisu zagarantovani", cnr "nijesu zagarantovani")
- Legal risk disclaimer poora (legal.risk_disclaimer_body, not_advice, availability sab bhare)
- India-bandh hero/legal/rules teeno jagah saaf ("nuk është e disponueshme në Indi" / "не е достапна во Индија" / "nije dostupna u Indiji")
- Broker licence broker ka hai, hamara nahi; withdrawal band; password/OTP kabhi nahi
- Risk 4% / objective 7% / capital 15–25% ankde en.json jaise hi
- Koi deploy/LIVE nahi hua

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli wave ki bhasha usi kram mein draft hogi.

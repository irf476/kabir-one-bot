# I18N Draft 50 Report — 13 Dec 2026

Keiyo, Marakwet, Tugen aur Cherangany anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/eyo.json` — Keiyo draft, 118/118
- `locales/enb.json` — Marakwet draft, 118/118
- `locales/tuy.json` — Tugen draft, 118/118
- `locales/qcg.json` — Cherangany draft, 118/118
- `languages.json` — eyo/enb/tuy/qcg suchi mein nahi the, nayi entry jodi (kul suchi 203 → 207, RTL 12), sab status draft, `live_allowed: false`

Ye chaaron Kalenjin-samooh ki boli hain; draft kln (Kalenjin) aadhaar par har boli ke shabd/vakyaansh badal kar likhe gaye (eyo/tuy mein kanuni/konyit/rabishek prayog, enb/qcg mein toroitet/pesai prayog, greeting "Chamgei"). kln se identical string: eyo 35/118, enb 59/118, tuy 36/118, qcg 62/118 — baaki boli ke hisab se badli hui.

## Coverage (asal `check_i18n.py` chalaya, exit 0)
- Bhasha kul 207 (RTL 12), en strings 118
- eyo 100%, enb 100%, tuy 100%, qcg 100% — sab draft, live=False
- Kul ab **182 bhasha draft 100%** hain (pichli 178 + nayi 4)
- **PASS: sab jaanch sahi**
- Key parity alag jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar

## Niyam barkarar
Vaada/guarantee/tip kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf (India shabd 3 jagah har file mein), broker licence broker ka (hamara nahi), withdrawal band + password/OTP kabhi nahi, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam barkarar. Koi deploy/LIVE nahi.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

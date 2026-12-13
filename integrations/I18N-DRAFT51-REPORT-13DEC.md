# I18N Draft 51 Report — 13 Dec 2026

Endo, Aror, Pokot North aur Sengwer anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/eno.json` — Endo draft, 118/118
- `locales/aor.json` — Aror draft, 118/118
- `locales/pkn.json` — Pokot North draft, 118/118
- `locales/sen.json` — Sengwer draft, 118/118
- `languages.json` — eno/aor/pkn/sen suchi mein nahi the, nayi entry jodi (kul suchi 207 → 211, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` bhi asal ginati 211 par sudhaara

Ye chaaron Kalenjin-samooh ki boli hain; draft sabse kareebi boli ke aadhaar par har boli ke shabd/vartani badal kar likhe gaye (eno←enb Marakwet, sen←qcg Cherangany, aor←tuy Tugen, pkn←pko Pokot; eno/sen mein kanuni/konyit prayog, aor mein toroitet/pesai prayog, pkn mein uttari vartani, greeting "Chamgei/Chamge"). Aadhaar se identical string: eno 61/118, aor 60/118, pkn 52/118, sen 46/118 — baaki boli ke hisab se badli hui.

## Coverage (asal `check_i18n.py` chalaya, exit 0)
- Bhasha kul 211 (RTL 12), en strings 118
- eno 100%, aor 100%, pkn 100%, sen 100% — sab draft, live=False
- Kul ab **186 bhasha draft 100%** hain (pichli 182 + nayi 4)
- **PASS: sab jaanch sahi**
- Key parity alag jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar

## Niyam barkarar
Vaada/guarantee/tip kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf (India shabd 3 jagah har file mein), broker licence broker ka (hamara nahi), withdrawal band + password/OTP kabhi nahi, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam barkarar. Koi deploy/LIVE nahi.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

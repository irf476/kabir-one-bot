# I18N Draft 97 Report — 13 Dec 2026

Zezuru North West, Karanga North West, Kalanga North West aur Nambya North
West anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/zez8.json` — Zezuru North West draft, 118/118 (base zez, 35 strings alag)
- `locales/kck14.json` — Karanga North West draft, 118/118 (base kck, 12 strings alag)
- `locales/kck15.json` — Kalanga North West draft, 118/118 (base kck2, 24 strings alag)
- `locales/nmq7.json` — Nambya North West draft, 118/118 (base nmq, 21 strings alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 389 → 393, RTL 12),
  sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 393

## Coverage (asal check_i18n.py chalaya, exit 0)
- Bhasha kul 393 (RTL 12), en strings 118
- zez8 100%, kck14 100%, kck15 100%, nmq7 100% — sab draft, live=False
- Kul ab **369 bhasha draft 100%** hain (pichli 365 + nayi 4)
- **PASS: sab jaanch sahi**
- Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0,
  `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi,
  India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf,
  har key ke ankde en.json se match (risk 4% / objective 7% / capital
  15–25% samet)

## Niyam barkarar
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk
disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker
licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi
manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise,
brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli variants hain, kareebi base par North aur West dono ke
pakke maloom boli-shabd/spelling badlav ka sangam (merge) karke bane
draft hain; har badli string disha wali file se li gayi hai, jhootha
native shabd kahin nahi ghada:
- zez8 base zez se 35/118 alag (uttari zez3 ke 12: ona,
  imeyiri/pasiwedhi/webhusaiti, akaunti yako wega, isa miganhu + paschimi
  zez5 ke 24: nhasi, rimwe nerimwe, tarisa/tariswa, kushanda, mamiriro,
  yakamirira, chengetedza mari yako kutanga, tangira pano, enda mberi,
  simba rinogara mumaoko ako, ruchiva, meseji; ekmatra overlap
  how_it_works.step_4_body mein dono badlav alag shabdon par the, isliye
  jod diye — "Ona odha rimwe nerimwe, …")
- kck14 base kck se 12/118 alag (uttari kck4 ke 11: sei greeting,
  ona/anoonekwa/inoonekwa, taura, nzwisisa + paschimi kck8 ka 1: mahwi;
  takraav robot.greeting mein uttari attested sei chuna, paschimi
  senyi-drop nahi liya kyunki woh pakka paschimi shabd nahi, sirf
  avoidance device tha; Kalanga/Ndebele roop import nahi kiye)
- kck15 base kck2 se 24/118 alag (uttari kck5: shala, shandula/shandulo,
  dumila/duma, nthu, iphiri, dwilila mbeli + paschimi kck11: shango,
  linga, leba, tjini, ng'umba, ikaale, mahhuba; 8 takraav strings mein
  alag shabdon wale 4 badlav jod diye — shango+shandula,
  shango+shandulo+rinodumilwa, leba+shandula, shango+rinodumilwa;
  ek hi shabd par uttari roop chuna aur poori file mein wahi rakha —
  nthu (paschimi nnu nahi) aur shandula/shandulo (paschimi dabila nahi,
  kyunki uttari ke paas verb+noun dono hain); native review nnu/dabila
  pasand kare to 7 strings badalni hongi)
- nmq7 base nmq se 21/118 alag (uttari nmq3 ke 13: mawhi, tengisa stem +
  paschimi nmq5 ke 9: ipya, ngweno, lulamisa, ose, ingumba, chishoma,
  chimwe, bhuza; ekmatra overlap errors.invalid_input mein dono badlav
  alag shabdon par the, isliye jod diye — "Ndapota ululamisa mawhi
  awakaisa, wobva waedza zvakare."; Kalanga/South/East roop import nahi)
Har file ke `_meta.note` mein native review ki shart saaf hai.
Native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi;
agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 96 Report — 13 Dec 2026

Ndau North East, Manyika North West, Korekore North West aur Tawara North
West anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc8.json` — Ndau North East draft, 118/118 (base ndc2, 67 strings alag)
- `locales/mxc8.json` — Manyika North West draft, 118/118 (base mxc, 47 strings alag)
- `locales/koc8.json` — Korekore North West draft, 118/118 (base koc, 71 strings alag)
- `locales/taw8.json` — Tawara North West draft, 118/118 (base taw2, 19 strings alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 385 → 389, RTL 12),
  sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 389

## Coverage (asal check_i18n.py chalaya, exit 0)
- Bhasha kul 389 (RTL 12), en strings 118
- ndc8 100%, mxc8 100%, koc8 100%, taw8 100% — sab draft, live=False
- Kul ab **365 bhasha draft 100%** hain (pichli 361 + nayi 4)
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
Ye chaaron boli variants hain, kareebi base par dono dishaon ke pakke
maloom boli-shabd/spelling badlav ka sangam (merge) karke bane draft hain;
har badli string disha wali file se li gayi hai, jhootha native shabd
kahin nahi ghada:
- ndc8 base ndc2 se 67/118 alag (uttari ndc4: nge-→ne-, -betser-→-batsir-
  rubatsiro, ere→here + poorvi ndc5: ch→c spelling, mari→mare, vereketa,
  shangu; ek hi shabd par dono badlav mile to jod diye, ngemari→nemare;
  takraav wali jagah ek samaan shabd ke liye uttari rubatsiro rakha, isliye
  poorvi besero kahin nahi aaya — nav.support, support.heading,
  robot.paid_service_note, rules.disclaimer; native NE review is chunav
  ki pushti kare; dakshini ndc3 aur paschimi ndc6 roop nahi liye)
- mxc8 base mxc se 47/118 alag (uttari mxc3: -no-→-ngo- present spelling,
  kubva→kubwa, va-→wa- watengi + paschimi mxc5: mubatsiri, rubatsiro,
  kubatsira, tiudzei, onai, anoonekwa; ek hi shabd par dono badlav mile
  to jod diye, anovonekwa→angoonekwa, inovonekwa→ingoonekwa; dakshini
  senyi/nyamusi aur mxc4/mxc6/mxc7 roop nahi liye)
- koc8 base koc se 71/118 alag (uttari koc3: njodzi hombe, kuwanikwa,
  zvino, pamba, gadzira akaunti, tarisa, mutauro wako wega, hatikudzoreri,
  screenshot yoga + paschimi koc5: kuzvibata, mitemo/mutemo, rubatsiro,
  choga, chinangwa, kukara, cherekedza, dzoserwa, -mbofa roop, poori
  auth.otp_note paschimi kyunki usmein kuchikwata chedu pehle se hai;
  takraav mein uttari shabd rakha — gadzira akaunti (vaka nahi), zvino
  (panguva ino nahi, isliye panguva ino kahin nahi aaya); native NW
  review in chunavon ki pushti kare; koc2/koc4/koc6/koc7 roop nahi
  dohraye, Tonga shabd nahi daale)
- taw8 base taw2 se 19/118 alag (uttari taw3: mhoroi, tawura/tawurai,
  mutauro wako wekunyumba, pindai/yenyu/vhurai, seiko + paschimi taw6:
  kwaziwai, ikozvino, tarisa, ona, apa, enderera mberi; ekmatra seedha
  takraav robot.greeting mein dono abhivaadan jod diye — "Mhoroi,
  kwaziwai!" — native NW review iski pushti kare; taw4/taw5/taw7 roop
  nahi dohraye)
Har file ke `_meta.note` mein native review ki shart saaf hai.
Native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi;
agli planned bhashaon ka draft usi kram mein hoga.

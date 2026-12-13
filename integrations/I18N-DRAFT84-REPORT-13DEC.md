# I18N Draft 84 — Tawara, Dema, Korekore South, Budya (13 Dec 2026)

Kabir One Bot i18n draft batch 84. Chaaron nayi locale files, sab draft,
`live_allowed: false`. Koi deploy/LIVE nahi hua.

## Files

- `locales/taw2.json` — Tawara (chiTawara) draft, 118/118. Base koc (Korekore),
  base se 4/118 strings alag (Makadii/seiko greeting, tawura spelling, kunyumba).
- `locales/dem2.json` — Dema (chiDema) draft, 118/118. Base koc,
  base se 25/118 strings alag (adab-wale imperative -i, yenyu/Imi roop,
  Onai/Kumusha/Rubatsiro/dzese jaise parivaar roop).
- `locales/koc2.json` — Korekore South (chiKorekore South) draft, 118/118.
  Base koc + zez dakshini roop, base se 62/118 strings alag
  (ngozi, mirau, nhanho, mhindu, pazana, dzese/wese/yese).
- `locales/bud2.json` — Budya (chiBudya) draft, 118/118. Base sn2 (Shona
  Zimbabwe) + zez/koc padosi roop, base se 59/118 strings alag
  (ndokumbira, chivavariro, kuzvitonga, mirayiro, parizvino).
- `languages.json` — chaaron nayi entry jodi (kul suchi 337 → 341, RTL 12),
  sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 341.

## Coverage (asal check_i18n.py chalaya, exit 0)

- Bhasha kul 341 (RTL 12), en strings 118.
- taw2 100%, dem2 100%, koc2 100%, bud2 100% — sab draft, live=False.
- Kul ab **317 bhasha draft 100%** hain (pichli 313 + nayi 4).
- **PASS: sab jaanch sahi.**
- Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0,
  `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi,
  India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf,
  4/7/15/25 ankde rules mein maujood.

## Niyam barkarar

Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk
disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker
licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi
manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise,
brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note

Ye chaaron Zimbabwe Shona-parivaar boliyan hain, kareebi base par sirf pakke
maloom boli-shabd/spelling badal kar bane draft hain — Tawara base se sirf
4 strings alag hai kyunki pakka Tawara shabd-kosh seemit hai; Dema ke alag
shabd-kosh ka bharosemand saboot nahi mila isliye sirf surakshit parivaar
roop badle gaye. Jhootha native shabd kahin nahi ghada; har file ke
`_meta.note` mein native review ki shart saaf hai. Native-verified hone ka
daava nahi hai.

## Agla kadam

Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi;
agli planned bhashaon ka draft usi kram mein hoga.

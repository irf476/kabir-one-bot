# I18N Draft 61 Report — 13 Dec 2026

## Nayi draft bhashayein

- Jiji (`jii`) — `~/workspace/goals/kabir-one-bot/files/i18n/locales/jii.json`
- Vinza (`vin`) — `~/workspace/goals/kabir-one-bot/files/i18n/locales/vin.json`
- Tongwe (`tny`) — `~/workspace/goals/kabir-one-bot/files/i18n/locales/tny.json`
- Holoholo (`hoo`) — `~/workspace/goals/kabir-one-bot/files/i18n/locales/hoo.json`

Chaaron English master `en.json` se banayi gayi hain. Har file mein `_meta` ke alawa **118/118 strings**, exact key parity, missing 0, extra 0 aur empty values 0 hain.

## Languages index

`~/workspace/goals/kabir-one-bot/files/i18n/languages.json` mein chaaron nayi entries jodi gayin:

- `jii` — Jiji / Kijiji
- `vin` — Vinza / Kivinza
- `tny` — Tongwe / Kitongwe
- `hoo` — Holoholo / Kiholoholo

Sab `direction: ltr`, `status: draft`, `live_allowed: false`, `wave: 3` hain. Kul suchi ab **251 bhashayein** hai, jinmein **12 RTL** hain.

## Suraksha aur niyam jaanch

- Vaada, guarantee ya buy/sell tip ka daava nahi; aise shabd sirf saaf manaahi/disclaimer ke sandarbh mein hain.
- Poora legal risk disclaimer maujood hai.
- India mein service uplabdh nahi / band hai — hero, legal aur rules hisson mein saaf likha hai.
- Broker licence broker ka hai, Kabir One Bot ka nahi.
- Withdrawal permission band rakhna lazmi hai.
- Password ya one-time code kabhi nahi maanga jayega.
- Risk **4%**, objective **7%** aur capital use **15–25%** barkarar hain.
- `{currency}` placeholder har file mein barkarar hai.
- English se identical sirf brand name `Kabir One Bot` hai.

## Checker saboot

Asal `check_i18n.py` chalaya gaya:

```text
bhasha kul: 251 (RTL 12)
en strings: 118
  jii: status=draft coverage=100% live=False
  vin: status=draft coverage=100% live=False
  tny: status=draft coverage=100% live=False
  hoo: status=draft coverage=100% live=False
PASS: sab jaanch sahi
```

Pichli verified ginati 222 thi; in chaar ke baad kul **226 bhasha draft 100% coverage** par hain.

## Live sthiti

Koi deploy ya LIVE nahi hua. Chaaron sirf draft hain.

## Agla kadam

Native-speaker review, legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; tab tak agli planned bhashaon ka draft usi kram mein banega.

# I18N Draft 8 Report — Turkish + Marathi (13 Dec 2026)

## Kya bana
- `files/i18n/locales/tr.json` — Turkish draft, en.json ki saari 118 string.
- `files/i18n/locales/mr.json` — Marathi draft, en.json ki saari 118 string.
- `files/i18n/languages.json` — tr aur mr status `planned` se `draft`, `live_allowed: false` barkarar.

## Niyam jaanch
- Vaada/guarantee/tip kahin nahi — har disclaimer mein "getiriler garanti edilmez / परताव्याची हमी नाही" jaisi saaf manaahi.
- Legal risk disclaimer poora (hero, product, pricing, rules, payment, dashboard, support, robot, footer, legal).
- India-bandh saaf: hero availability, legal availability aur rules — teeno jagah "Hindistan'da sunulmamaktadır / भारतात उपलब्ध नाही".
- Broker licence broker ka hai, hamara nahi; withdrawal band; password/OTP kabhi nahi.
- Risk 4% / objective 7% / capital 15–25% ankde en.json jaise ke taise; `{currency}` placeholder barkarar.
- Dono `_meta.status = "draft"`, `live_allowed = false` — koi deploy/LIVE nahi.

## Coverage (asal check_i18n.py chalaya)
- Bhasha kul 134 (RTL 11), en strings 118.
- tr: status=draft coverage=100% live=False
- mr: status=draft coverage=100% live=False
- Kul 16 bhasha draft 100%: hi, ur, ar, es, fr, pt, de, sw, zh-Hans, ja, ko, ru, tr, bn, mr, id.
- **PASS: sab jaanch sahi**

## Agla kadam
Review aur Kabir ki haan ke baad hi koi bhasha live; agli wave ki bhasha usi kram mein draft hogi.

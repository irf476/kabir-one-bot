# I18N Draft 7 Report — Korean + Russian (13 Dec 2026)

## Kya bana
- `files/i18n/locales/ko.json` — Korean draft, en.json ki saari 118 string.
- `files/i18n/locales/ru.json` — Russian draft, en.json ki saari 118 string.
- `files/i18n/languages.json` — ko aur ru status `planned` se `draft`, `live_allowed: false` barkarar.

## Niyam jaanch
- Vaada/guarantee/tip kahin nahi — har disclaimer mein "수익은 보장되지 않습니다 / доходность не гарантируется" jaisi saaf manaahi.
- Legal risk disclaimer poora (hero, product, pricing, rules, payment, dashboard, support, robot, footer, legal).
- India-bandh saaf: hero availability, legal availability aur rules — teeno jagah "현재 인도에서는 이용할 수 없습니다 / недоступна в Индии".
- Broker licence broker ka hai, hamara nahi; withdrawal band; password/OTP kabhi nahi.
- Risk 4% / objective 7% / capital 15–25% ankde en.json jaise ke taise; `{currency}` placeholder barkarar.
- Dono `_meta.status = "draft"`, `live_allowed = false` — koi deploy/LIVE nahi.

## Coverage (asal check_i18n.py chalaya)
- Bhasha kul 134 (RTL 11), en strings 118.
- ko: status=draft coverage=100% live=False
- ru: status=draft coverage=100% live=False
- Kul 14 bhasha draft 100%: hi, ur, ar, es, fr, pt, de, sw, zh-Hans, ja, ko, ru, bn, id.
- **PASS: sab jaanch sahi**

## Agla kadam
Review aur Kabir ki haan ke baad hi koi bhasha live; agli wave ki bhasha usi kram mein draft hogi.

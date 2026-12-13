# I18N Draft 9 Report — Tamil + Telugu (13 Dec 2026)

## Kya bana
- `files/i18n/locales/ta.json` — Tamil draft, en.json ki saari 118 string.
- `files/i18n/locales/te.json` — Telugu draft, en.json ki saari 118 string.
- `files/i18n/languages.json` — ta aur te status `planned` se `draft`, `live_allowed: false` barkarar.

## Niyam jaanch
- Vaada/guarantee/tip kahin nahi — har disclaimer mein "வருவாய்க்கு உத்தரவாதம் இல்லை / రాబడికి హామీ లేదు" jaisi saaf manaahi.
- Legal risk disclaimer poora (hero, product, pricing, rules, payment, dashboard, support, robot, footer, legal).
- India-bandh saaf: hero availability, legal availability aur rules — teeno jagah "இந்தியாவில் கிடைக்கவில்லை / భారతదేశంలో అందుబాటులో లేదు".
- Broker licence broker ka hai, hamara nahi; withdrawal band; password/OTP kabhi nahi.
- Risk 4% / objective 7% / capital 15–25% ankde en.json jaise ke taise; `{currency}` placeholder barkarar.
- Dono `_meta.status = "draft"`, `live_allowed = false` — koi deploy/LIVE nahi.

## Coverage (asal check_i18n.py chalaya)
- Bhasha kul 134 (RTL 11), en strings 118.
- ta: status=draft coverage=100% live=False
- te: status=draft coverage=100% live=False
- Kul 18 bhasha draft 100%: hi, ur, ar, es, fr, pt, de, sw, zh-Hans, ja, ko, ru, tr, bn, ta, te, mr, id.
- **PASS: sab jaanch sahi** (exit 0)

## Agla kadam
Review aur Kabir ki haan ke baad hi koi bhasha live; agli wave ki bhasha usi kram mein draft hogi.

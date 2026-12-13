# I18N Draft Report — 13 Dec 2026

## Kya hua
- English mukhya file `i18n/locales/en.json` ki saari **118 string** ka anuvaad draft bhara gaya:
  - **Hindi (Devanagari)** — `i18n/locales/hi.json`
  - **Swahili** — `i18n/locales/sw.json`
- Anuvaad saaf aur peshevar rakha gaya. Vaada, guarantee ya buy/sell tip wala koi shabd nahi — jahan English mein "not guaranteed / no promise" jaisi saaf manaahi thi, wahi manaahi Hindi aur Swahili mein bhi poori rakhi gayi.
- Saare disclaimer poore bhare gaye: hero, product, how-it-works, pricing, rules, payment, dashboard, support, robot, footer aur legal risk disclaimer, not-advice aur availability body.
- India bandh ki baat har jagah saaf rakhi gayi (hero, legal, rules) — "yeh seva is samay Bharat mein uplabdh nahi hai" / "Huduma haipatikani India kwa sasa".
- Rahbar robot ki pehli line Hindi mein Kabir ke tay shabd mein rakhi gayi.
- `{currency}` placeholder dono bhashaon mein barkarar rakha gaya.

## Status — live NAHI
- Dono bhashaon ka status **draft** hai aur **live_allowed: false** hai.
- Review aur Kabir ki haan bina koi bhasha live nahi hogi. Legal disclaimer ki jaanch bhi lazmi hai.
- Koi deploy, network call ya LIVE kaam nahi hua.

## Jaanch (asal chalayi gayi)
`check_i18n.py` chalaya gaya — **PASS: sab jaanch sahi**
- Bhasha kul: 134 (RTL 11)
- English strings: 118
- **hi: status=draft coverage=100% live=False**
- **sw: status=draft coverage=100% live=False**
- Baaki draft bhashayein (ur, ar, es, fr, pt, de, zh-Hans, ja) abhi 0% hain, live nahi.
- Alag jaanch: dono file mein 118/118 key bhare, khali 0, placeholder mel sahi.

## Agla kadam
Kabir Hindi draft padhkar haan dein to Hindi review aage badhe; Swahili ke liye Kenya ke sthaniya reviewer ki jaanch ke baad hi live ki baat hogi. Uske baad agli bhasha (Urdu/Arabic) ka draft isi kram se.

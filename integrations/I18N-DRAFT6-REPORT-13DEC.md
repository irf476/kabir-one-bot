# I18N Draft 6 Report — Bengali + Indonesian (13 Dec 2026)

## Kya bana
- `files/i18n/locales/bn.json` — Bengali (বাংলা) anuvaad draft, en.json ki saari **118/118 string** bhari.
- `files/i18n/locales/id.json` — Indonesian (Bahasa Indonesia) anuvaad draft, en.json ki saari **118/118 string** bhari.
- `files/i18n/languages.json` — `bn` aur `id` ka status `planned` se **draft** kiya gaya; `live_allowed: false` barkarar. Checker nayi files ko khud utha raha hai (languages.json ki list se chalta hai), alag badlav ki zaroorat nahi padi.

## Bandhe niyam
- Dono `_meta.status = "draft"`, `live_allowed = false` — review aur Kabir ki haan bina live nahi. Koi deploy/LIVE nahi hua.
- Vaada/guarantee/tip kahin nahi: har disclaimer mein saaf manaahi rakhi hai (Bengali: "রিটার্ন নিশ্চিত নয়"; Indonesian: "hasil tidak dijamin"), "not a promise / no promise" wali baat dono bhashaon mein poori hai.
- Legal risk disclaimer poora bhara hai (`legal.risk_disclaimer_body`, `legal.not_advice_body`, `legal.availability_body` samet saare 13 disclaimer key).
- India-bandh saaf: hero availability note, legal availability aur rules — teeno jagah dono bhashaon mein likha hai ki seva is samay India mein uplabdh nahi.
- Broker licence broker ka hai, hamara nahi; withdrawal band; password/OTP kabhi nahi — sab barkarar.
- Ankde en.json jaise: risk 4%, objective 7%, capital 15–25%; `{currency}` placeholder barkarar.

## Jaanch (asal chalaya)
`python3 check_i18n.py` — exit 0, **PASS: sab jaanch sahi**
- Bhasha kul: 134 (RTL 11), en strings: 118
- Draft 100% coverage, live=False: hi, ur, ar, es, fr, pt, de, sw, zh-Hans, ja, **bn**, **id** — kul **12 bhasha draft 100%**
- Alag jaanch: bn/id dono 118 key, 118 bhare, keys en se poora mel, placeholder sahi.

## Agla kadam
Bengali/Indonesian review (native reviewer + legal disclaimer jaanch) aur Kabir ki haan ke baad hi live ka faisla; uske baad agli planned bhashaon ka draft usi kram mein.

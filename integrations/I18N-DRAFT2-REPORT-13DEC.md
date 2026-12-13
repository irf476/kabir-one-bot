# I18N Draft 2 Report — Urdu + Arabic (13 Dec 2026)

## Kya hua
- `locales/ur.json` — en.json ki **118/118 string** Urdu anuvaad draft bhara gaya.
- `locales/ar.json` — en.json ki **118/118 string** Arabic anuvaad draft bhara gaya.
- Dono saaf peshevar bhasha mein; vaada/guarantee/tip kahin nahi — har disclaimer
  mein "koi guarantee nahi / munafe ka vaada nahi" saaf likha hai.
- Legal risk disclaimer poora anuvaad (forex/crypto risk, poora capital khone
  ka khatra, objective/risk sirf planning parameter, afford karne layak paisa,
  independent professional salah).
- India-bandh saaf: hero availability, legal availability aur rules — teeno
  jagah "yeh seva is waqt Bharat/India mein dastiyab nahi" Urdu aur Arabic dono mein.
- Broker licence broker ka hai, hamara nahi — legal hisse mein saaf.
- Withdrawal permission band, password/OTP kabhi nahi manga jayega — har
  sambandhit hisse mein barkarar.
- Risk 4%, objective 7%, capital 15–25% — ankde en.json jaise hi.
- `{currency}` placeholder dono mein barkarar.
- Brand naam "Kabir One Bot" aur Rahbar greeting ka mool roop barkarar.
- Dono RTL bhashayein: `_meta.direction = "rtl"`, note mein RTL disha saaf
  likhi hai taaki website/app par layout daayein-se-baayein lage.

## Status (live NAHI)
- Dono `_meta.status = "draft"`, `live_allowed = false`.
- Review aur Kabir ki haan bina live nahi hoga. Legal disclaimer ki jaanch
  lazmi hai, khaaskar Arabic/Urdu kanooni shabdavali ki.

## Checker asal output
`python3 check_i18n.py` chalaya gaya:
- Bhasha kul: 134 (RTL 11)
- en strings: 118
- hi: draft 100% | **ur: draft 100%** | **ar: draft 100%** | sw: draft 100%
- es/fr/pt/de/zh-Hans/ja: draft 0% (abhi khaali scaffold)
- **PASS: sab jaanch sahi** (exit 0)

## Kya NAHI hua
- Koi deploy nahi, koi network nahi, LIVE nahi. Sirf draft files bhari gayin.

## Agla kadam
Agli bhasha jodi (Spanish + French) ka draft usi kram mein; Urdu/Arabic
review ke baad hi live ka faisla.

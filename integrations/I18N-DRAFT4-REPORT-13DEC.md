# I18N Draft 4 Report — Portuguese + German (13 Dec 2026)

## Kya hua
- `locales/pt.json` — en.json ki **118/118 string** Portuguese anuvaad draft bhara gaya.
- `locales/de.json` — en.json ki **118/118 string** German anuvaad draft bhara gaya.
- Dono saaf peshevar bhasha mein; vaada/guarantee/tip kahin nahi — har disclaimer
  mein "as rentabilidades não são garantidas / Renditen sind nicht garantiert"
  aur "munafe ka vaada nahi" (não promete lucro / kein Gewinnversprechen) saaf
  likha hai. Tip shabd sirf manaahi mein hai (não dou dicas de compra ou
  venda / keine Kauf- oder Verkaufstipps).
- Legal risk disclaimer poora anuvaad (forex/crypto risk, poora capital khone
  ka khatra, objective/risk sirf planning parameter, afford karne layak paisa,
  independent professional salah).
- India-bandh saaf: hero availability, legal availability aur rules — teeno
  jagah "yeh seva is waqt Índia/Indien mein dastiyab nahi" Portuguese aur
  German dono mein.
- Broker licence broker ka hai, hamara nahi — legal hisse mein saaf.
- Withdrawal permission band, password/OTP kabhi nahi manga jayega — har
  sambandhit hisse mein barkarar.
- Risk 4%, objective 7%, capital 15–25% — ankde en.json jaise hi
  (script se jaanch: numbers_match_en True dono mein).
- `{currency}` placeholder dono mein barkarar (script se jaanch bhi hui).
- Brand naam "Kabir One Bot" aur Rahbar greeting ka mool roop barkarar.
- Dono LTR bhashayein: `_meta.direction = "ltr"`.

## Status (live NAHI)
- Dono `_meta.status = "draft"`, `live_allowed = false`.
- Review aur Kabir ki haan bina live nahi hoga. Legal disclaimer ki jaanch
  lazmi hai, khaaskar Portuguese/German kanooni shabdavali ki.
- Koi deploy nahi hua, website/app par kuch nahi laga.

## Checker asal output
`python3 check_i18n.py` chalaya gaya (exit 0):
- Bhasha kul: 134 (RTL 11)
- en strings: 118
- hi: draft 100%, ur: draft 100%, ar: draft 100%, es: draft 100%,
  fr: draft 100%, **pt: draft 100%**, **de: draft 100%**, sw: draft 100%
  — sab live=False
- zh-Hans/ja: draft 0% (abhi khali scaffold)
- **PASS: sab jaanch sahi**

Kul 8 bhasha draft 100% (hi, ur, ar, es, fr, pt, de, sw), sab draft,
koi live nahi.

## Agla kadam
Chinese Simplified (zh-Hans) + Japanese (ja) draft usi kram mein; live sirf
review aur Kabir ki haan ke baad.

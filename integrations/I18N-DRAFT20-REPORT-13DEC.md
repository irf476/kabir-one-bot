# I18N Draft 20 Report — 13 Dec 2026

## Scope

Slovenian (`sl`), Lithuanian (`lt`), Latvian (`lv`) aur Estonian (`et`) ke naye locale draft banaye gaye. Koi deploy ya LIVE publication nahi hua.

## Files

- `~/workspace/goals/kabir-one-bot/files/i18n/locales/sl.json` — Slovenian draft, 118/118 strings
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/lt.json` — Lithuanian draft, 118/118 strings
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/lv.json` — Latvian draft, 118/118 strings
- `~/workspace/goals/kabir-one-bot/files/i18n/locales/et.json` — Estonian draft, 118/118 strings
- `~/workspace/goals/kabir-one-bot/files/i18n/languages.json` — `sl`, `lt`, `lv`, `et` status `planned` se `draft`; `live_allowed: false`

## Coverage and checks

- Har nayi file mein `en.json` ke saath exact nested-key parity hai.
- Har file mein 118/118 content strings bhari hui hain; khali string 0 hai.
- `{currency}` placeholder har file mein barkarar hai.
- `python3 check_i18n.py` chalaya gaya:
  - Kul bhasha: 134 (RTL 11)
  - English strings: 118
  - `sl`: draft, 100%, live False
  - `lt`: draft, 100%, live False
  - `lv`: draft, 100%, live False
  - `et`: draft, 100%, live False
  - Result: **PASS: sab jaanch sahi**
- Kul ab **62 bhasha draft 100%** hain.

## Rules preserved

- Vaada, guarantee ya buy/sell tip ka daava nahi; sirf saaf manaahi wali bhasha hai.
- Legal risk disclaimer aur baaki disclaimer poore bhare gaye hain.
- India mein service unavailable hona hero, legal aur rules teeno jagah saaf likha hai.
- Broker licence broker ki hai, hamari nahi.
- Withdrawal permission band rakhna aur password/OTP kabhi share na karna saaf likha hai.
- Risk 4%, objective 7%, capital use 15–25% ankde barkarar hain.

## Release gate

Ye chaaron sirf draft hain. Native-language review, legal review aur Kabir ki explicit haan ke bina koi bhasha live nahi hogi.

## Next step

Review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein banega.

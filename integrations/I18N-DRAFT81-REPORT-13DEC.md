# I18N Draft 81 Report — 13 Dec 2026

Kalanga, Venda (Zimbabwe), Sotho (Zimbabwe) aur Xhosa (Zimbabwe) anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `i18n/locales/kck2.json` — Kalanga (chiKalanga) draft, 118/118
- `i18n/locales/ven2.json` — Venda (Zimbabwe) (chiVenda) draft, 118/118
- `i18n/locales/st2.json` — Sotho (Zimbabwe) (Sesotho) draft, 118/118
- `i18n/locales/xh2.json` — Xhosa (Zimbabwe) (isiXhosa) draft, 118/118
- `i18n/languages.json` — chaaron nayi entry jodi (kul suchi 325 → 329, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 329

## Coverage (asal `check_i18n.py` chalaya, exit 0)
- Bhasha kul 329 (RTL 12), en strings 118
- kck2 100%, ven2 100%, st2 100%, xh2 100% — sab draft, live=False
- Kul ab **305 bhasha draft 100%** hain (pichli 301 + nayi 4)
- **PASS: sab jaanch sahi**
- Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf

## Niyam barkarar
Vaada/guarantee/tip kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh hero/legal/rules teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band + password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
- **Kalanga (kck2):** base nmq.json (Nambya, sabse kareebi parivaar); 46/118 strings alag, lekin sirf 7 pakke Kalanga shabd/spelling ke badlaav baar-baar aaye — imali→mali, vona→bona, ndapota→ndakumbila, mazuva→mazhuba, jose→dzose, gore→gole, batsira→batsha. Baaki 72 strings base jaisi, takneeki loanword. Asal native Kalanga nahi, parivaar-aadharit draft hai.
- **Venda Zimbabwe (ven2):** base ve.json; 56/118 strings alag. Sirf pakke Shona-asar Zimbabwe shabd badle, noun-class concord mila kar — tshelede→mari, shango→nyika (desh; "shango loṱhe" poori duniya wala arth barkarar), mulayo→mutemo, badela→bhadhara, mithelo→mitero, khombo→njodzi, mahala→mahara. Baaki base + loanword.
- **Sotho Zimbabwe (st2):** base st.json (Southern Sesotho); 99/118 strings alag. Zimbabwe Sotho (Birwa) Northern Sotho taraf se aaya hai, isliye sirf maloom standard Northern Sotho shabd/spelling badle (chelete→tšhelete, thuso→thušo, puo→polelo, Qala→Thoma, naha→naga, kapa→goba, ho→go aadi). Ye standard Northern Sotho roop hain — Birwa boli mein asal istemal native se confirm nahi hua.
- **Xhosa Zimbabwe (xh2):** base xh.json; 19 content strings alag. Koi ghada hua Zimbabwe-only boli shabd nahi joda — standard isiXhosa orthography Zimbabwe mein bhi lagbhag wahi hai, sirf pakke standard variants badle (jonga→khangela, Imali→Uhlobo lwemali, plan durations shabdon mein aadi).
- Chaaron native-verified nahi hain; har file ke `_meta.note` mein native review ki shart saaf hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

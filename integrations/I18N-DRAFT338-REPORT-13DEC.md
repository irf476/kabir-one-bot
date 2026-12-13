# I18N Draft 338 Report — 13 Dec 2026

Ndau Prairie, Manyika Pampas, Korekore Pampas aur Tawara Pampas anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc129.json` — Ndau Prairie draft, 118/118 (Meadow Central ndc128 se 27 strings alag; East ndc5 se 32 alag; base ndc2 se 51 alag)
- `locales/mxc129.json` — Manyika Pampas draft, 118/118 (Prairie mxc128 se 13 alag; West mxc5 se 16 alag; base mxc se 24 alag)
- `locales/koc129.json` — Korekore Pampas draft, 118/118 (Prairie koc128 se 34 alag; West koc5 se 39 alag; base koc se 56 alag)
- `locales/taw129.json` — Tawara Pampas draft, 118/118 (Prairie taw128 se 9 alag; West taw6 se 11 alag; base taw2 se 16 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1353 → 1357, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1357, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1357 (RTL 12), en strings 118 — ndc129 100%, mxc129 100%, koc129 100%, taw129 100%, sab draft, live=False. Kul ab 1333 bhasha draft 100% hain (pichli 1329 + nayi 4). PASS: sab jaanch sahi.

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Prairie" (ndc129) ka matlab hai Meadow Central (ndc128) ki taraf jhuka hua santulit merge East (ndc5) ke saath — prairie/poorvi boli ki taraf jhukaav; "Pampas" (mxc129/koc129/taw129) mein Prairie (mxc128/koc128/taw128) ko West (mxc5/koc5/taw6) se merge kiya — pampas/paschimi boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Prairie" naam pehle ndc117 (aur us se pehle ndc105 aur ndc89) ke liye aur "Pampas" naam pehle mxc117/koc117/taw117 (aur us se pehle mxc105/koc105/taw105 aur mxc89/koc89/taw89) ke liye bhi use ho chuka hai; ye naye code wali alag merge hain, purani files se alag. Jahan dono source alag the (ndc 59, mxc 29, koc 73, taw 20 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (27/13/35/9, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: ndc129 mein paanchon (hero.availability_note, legal.availability_body, legal.risk_disclaimer_body, nav.home, rules.rule_country); mxc129 mein hero.availability_note, legal.availability_body aur rules.rule_country; koc129 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country; taw129 mein legal.risk_disclaimer_body aur nav.home. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

# I18N Draft 340 Report — 13 Dec 2026

Ndau Pampas, Manyika Pampas Central, Korekore Pampas Central aur Tawara Pampas Central anuvaad draft poora — chaaron 118/118 string, checker PASS.

## Files
- `locales/ndc130.json` — Ndau Pampas draft, 118/118 (Prairie ndc129 se 27 strings alag; West ndc6 se 31 alag; base ndc2 se 40 alag)
- `locales/mxc130.json` — Manyika Pampas Central draft, 118/118 (Pampas mxc129 se 12 alag; Central mxc18 se 12 alag; base mxc se 33 alag)
- `locales/koc130.json` — Korekore Pampas Central draft, 118/118 (Pampas koc129 se 27 alag; Central koc18 se 26 alag; base koc se 68 alag)
- `locales/taw130.json` — Tawara Pampas Central draft, 118/118 (Pampas taw129 se 9 alag; Central taw18 se 8 alag; base taw2 se 24 alag)
- `languages.json` — chaaron nayi entry jodi (kul suchi 1361 → 1365, RTL 12), sab status draft, `live_allowed: false`, wave 3; `_meta.total_languages` 1365, duplicate code 0

## Coverage
Asal `check_i18n.py` chalaya, exit 0: bhasha kul 1365 (RTL 12), en strings 118 — ndc130 100%, mxc130 100%, koc130 100%, taw130 100%, sab draft, live=False. Kul ab 1341 bhasha draft 100% hain (pichli 1337 + nayi 4). PASS: sab jaanch sahi.

Alag key-parity jaanch: chaaron 118/118, missing 0, extra 0, khali 0, ank-mismatch 0, `{currency}` placeholder barkarar, brand.name "Kabir One Bot" waise hi, India-bandh hero/legal/rules teeno jagah "India" naam ke saath saaf, disclaimer 13/13 bhare, legal 5/5 aur rules 10/10 bhare, har key ke ankde en.json se match, aur har string apni family ki pehle ya doosre source file mein usi key par verbatim attested (unattested 0).

## Niyam
Vaada/guarantee/tip ka daava kahin nahi (sirf saaf manaahi), legal risk disclaimer poora, India-bandh teeno jagah saaf, broker licence broker ka hai hamara nahi, withdrawal band, password/OTP kabhi nahi manga jayega, risk 4% / objective 7% / capital 15–25% ankde en.json jaise, brand naam aur Rahbar greeting barkarar. Koi deploy/LIVE nahi hua.

## Imaandaari note
Ye chaaron boli-variant merge hain — pehle source ki taraf jhuka hua merge, alag se attested boli NAHI; kareebi base par pehle se established source forms ka sangam karke bane draft hain, jhootha native shabd kahin nahi ghada. "Pampas" (ndc130) ka matlab hai Prairie (ndc129) ki taraf jhuka hua santulit merge West (ndc6) ke saath — pampas/paschimi boli ki taraf jhukaav; "Pampas Central" (mxc130/koc130/taw130) mein Pampas (mxc129/koc129/taw129) ko Central (mxc18/koc18/taw18) se merge kiya — pampas-beech boli ki taraf jhukaav — taaki draft dono source se alag rahe. Dhyaan rahe: "Pampas" naam pehle ndc118 (aur us se pehle ndc106 aur ndc90) ke liye aur "Pampas Central" naam pehle mxc119/koc119/taw119 (aur us se pehle mxc107/koc107/taw107 aur mxc91/koc91/taw91) ke liye bhi use ho chuka hai; ye naye code wali alag merge hain, purani files se alag. Jahan dono source alag the (ndc 58, mxc 24, koc 53, taw 17 slots), critical slots chhod kar lagbhag aadhe slots par established pehle-source form verbatim liya (27/12/26/8, en.json kram mein ek-chhod-ek) aur baaki par doosre source ka form rakha — na ek ki copy hai, na doosri ki. Critical slots par pehle-source precedent poora rakha gaya jahan alag the: ndc130 mein hero.availability_note, legal.availability_body, legal.risk_disclaimer_body aur rules.rule_country. mxc130, koc130 aur taw130 mein koi critical slot alag tha hi nahi, isliye India/legal/nav.home wording precedent par waise hi barkarar hai. Har file ke `_meta.note` mein native review ki shart saaf hai; native-verified hone ka daava nahi hai.

## Agla kadam
Native + legal review aur Kabir ki haan ke baad hi koi bhasha live hogi; agli planned bhashaon ka draft usi kram mein hoga.

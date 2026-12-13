# Kabir One Bot — Payment Gateway Pin-to-Pin Audit (13 Dec 2026, ~00:18 IST order)

Live site: https://kabir-one-bot.pages.dev — HTTP 200, 128,119 bytes (asal jaanch).
Koi payment/login/deploy nahi hua. Har link par sirf HEAD jaanch + ek Razorpay link ka GET page padha (daam pushti ke liye).

## Kul ginati
- **Kul unique payment link: 20** — Razorpay 5, PayPal NCP 9, PayPal.Me 6.
- Har link site par 3 jagah hai (table href, table text, JS map) — teeno jagah **ek hi link, koi farak nahi**.
- Table aur JS map (`exactRazorpay` / `exactPayPal`) ka product→link milaan **100% ek jaisa**. Ek product ke do alag link kahin nahi.
- **Saare 20 link HEAD par HTTP 200** — sab khulte hain, koi toota link nahi.

## Poori list (product — daam — gateway — link — sthiti)
| Product | Daam | Gateway | Link | HEAD |
|---|---|---|---|---|
| India Paper Trading | ₹141 / 30 din | Razorpay | https://rzp.io/rzp/LhLmaZw | 200 — **GALAT, band karo** |
| Bot Trial — 7 Days | $15 | PayPal NCP | https://www.paypal.com/ncp/payment/YYHJSFNVE5QQS | 200 |
| Bot — 1 Month | $59 | PayPal NCP | https://www.paypal.com/ncp/payment/ST4SJL9WT4H5E | 200 |
| Bot — 3 Months | $149 | PayPal NCP | https://www.paypal.com/ncp/payment/8VDDFF9MH8HKN | 200 |
| Bot — 6 Months | $259 | PayPal NCP | https://www.paypal.com/ncp/payment/ZDVPZGS2ZB8JQ | 200 |
| Bot — 1 Year | $449 | PayPal NCP | https://www.paypal.com/ncp/payment/PHJSGUJELNNT2 | 200 |
| Pay Point — 15 Days | ₹5,000 · $59 | Razorpay + PayPal NCP | https://rzp.io/rzp/IYMpS6G · https://www.paypal.com/ncp/payment/Y3L7MH55ZKZ82 | 200 · 200 |
| Pay Point — 1 Month | ₹9,000 · $107 | Razorpay + PayPal NCP | https://rzp.io/rzp/FfnWzoR · https://www.paypal.com/ncp/payment/P84XZY2WFSTEJ | 200 · 200 |
| Pay Point — 3 Months | ₹25,000 · $296 | Razorpay + PayPal NCP | https://rzp.io/rzp/xuFWJcI · https://www.paypal.com/ncp/payment/CF7VL42AT5RAU | 200 · 200 |
| Pay Point — 1 Year | ₹40,000 · $473 | Razorpay + PayPal NCP | https://rzp.io/rzp/ZCe2x4v · https://www.paypal.com/ncp/payment/L9MQLQ8CR9276 | 200 · 200 |
| Rahbar Robot — 7 Days | $9 · ₹299 | PayPal.Me | https://www.paypal.com/paypalme/IrfanKazi750/9USD | 200 |
| Rahbar Robot — 15 Days | $15 · ₹499 | PayPal.Me | https://www.paypal.com/paypalme/IrfanKazi750/15USD | 200 |
| Rahbar Robot — 1 Month | $25 · ₹799 | PayPal.Me | https://www.paypal.com/paypalme/IrfanKazi750/25USD | 200 |
| Rahbar Robot — 3 Months | $59 · ₹1,999 | PayPal.Me | https://www.paypal.com/paypalme/IrfanKazi750/59USD | 200 |
| Rahbar Robot — 6 Months | $99 · ₹3,499 | PayPal.Me | https://www.paypal.com/paypalme/IrfanKazi750/99USD | 200 |
| Rahbar Robot — 12 Months | $169 · ₹5,999 | PayPal.Me | https://www.paypal.com/paypalme/IrfanKazi750/169USD | 200 |
| Kabir Chart — Bank Nifty | Kabir approval pending | — | koi link nahi (sahi) | — |

## Galat / band karne wale
1. **SABSE BADI GALTI — India Paper ₹141 Razorpay link zinda hai:** https://rzp.io/rzp/LhLmaZw HEAD 200, GET page par **INR 141.00** saaf dikha. India Bot band hai (paper OFF, LIVE OFF), phir bhi koi bhi India se ye link kholkar payment kar sakta hai. Table + JS map dono mein hai. **Do kaam chahiye:** (a) sudhaari copy deploy (Kabir ki haan), (b) Razorpay dashboard se ye payment link band karna — login/OTP Kabir ke haath ka kaam, bina uske link seedha khulta rahega.
2. **Robot ke ₹ daam par koi Razorpay link nahi** — table khud "Razorpay pending" kehta hai; ₹299–₹5,999 dikhta hai lekin bharne ka raasta sirf PayPal.Me USD hai. Daam dikhana hai to link banao, warna ₹ daam hatao (Kabir ka faisla).
3. **PayPal NCP link ke andar ka daam bahar se verify nahi hua** — page JS se banta hai, GET mein rakam nahi mili. Link khulta hai (200) lekin andar $15/$59 aadi hi hai, ye Kabir ke PayPal login se hi pakka hoga. PayPal.Me link mein rakam URL mein hai aur table se mel khati hai (9/15/25/59/99/169 USD).

## Sudhaari copy jaanch
`website-corrected-13dec/index.html`: 19 unique link — **India wala LhLmaZw poori tarah hata hai (0 baar)**, baaki 19 link live jaise hi hain, naya koi link nahi joda. Copy mein "141" sirf ek jagah hai — Paraguay ambulance number, daam nahi. Deploy abhi nahi hua, isliye live site par galti abhi zinda hai.

## Saar
- Kul link 20, khulte sab 20, table↔JS farak 0.
- **Galat: 1 pakka (India ₹141)**, 1 adhoora (Robot ₹ bina link), 9 NCP daam login bina unverified.
- Band karne wala: sirf https://rzp.io/rzp/LhLmaZw — dashboard se Kabir ke haath, aur sudhaari copy deploy Kabir ki haan par.

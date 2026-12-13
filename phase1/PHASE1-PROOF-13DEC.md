# Kabir One Bot — Phase 1 Proof (13 Dec 2026, urgent order)

## 1. Assets inventory (asal paths)
- Production site: https://kabir-one-bot.pages.dev/ (13 Dec 09:46 UTC crawl se jaanch)
- Saaf preview (payment link 0): `files/website-boost-preview-13dec/index.html` (130,900 bytes) + `_worker.js`, `_routes.json`
- Preview branch package: `files/preview-branch-package-13dec/` (index.html, manifest, sw.js, icons, APK) — payment shabdon ki ginti 0
- Corrected draft: `files/website-corrected-13dec/index.html` (134,504 bytes; razorpay/paypal 10 ullekh — deploy nahi)
- Backend/integrations code: `files/integrations/` — 21 Python module (auth, backend, country_access, payment_ledger, order_engine, risk_engine, subscription, compliance, finance, health, leads, notifications, support, audit_vault, auto_engine, market_data, connection, core, paper_proof, working_proof) + adapters (oanda_practice, ig_demo, binance_testnet, ctrader_demo; india adapters maujood par gate se band)
- PWA: `files/pwa/` (manifest, service-worker, offline)
- MT5: `files/xm-mt5/` (DisciplineGuard.mq5, SignalEngine.mqh) — test-plan only
- APK: `~/workspace/your_files/Kabir-One-Bot.apk` = v9 preview = preview-branch APK, teeno ek hi file
  - Size 418,302 bytes, SHA-256 `87031a9f6d1d584f3b7f9665e7c6fd64f8ba8547e49dcaacab26b603f0244ad1`
  - Andar: AndroidManifest, classes.dex (4,196 bytes — patla wrapper), launcher icon, signature. Build version manifest se spasht nahi.
  - Android phone par install/login/button test: **BLOCKED** — asal phone Kabir ke haath mein hai; bina phone test APK ready daava nahi.

## 2. Production 19 payment links — ek-ek read-only jaanch (koi payment nahi)
Site khud kehti hai "Kul 19 payment links" aur saath mein "No India payment link is active" — **ye daava galat hai (Bug #1)**: neeche 4 Razorpay INR link + 6 Robot plan par INR daam maujood hain. India-block risk asal hai.

| # | Product | Daam | Gateway | Risk |
|---|---|---|---|---|
| 1-5 | Bot Trial 7d / 1m / 3m / 6m / 1y | $15/$59/$149/$259/$449 | PayPal NCP (YYHJSFNVE5QQS, ST4SJL9WT4H5E, 8VDDFF9MH8HKN, ZDVPZGS2ZB8JQ, PHJSGUJELNNT2) | Country gate bina koi bhi kharid sakta hai — VERIFIED desh 0 hai, isliye bikri abhi niyam ke khilaaf risk |
| 6-9 | Pay Point 15d/1m/3m/1y | ₹5,000/₹9,000/₹25,000/₹40,000 | Razorpay rzp.io (IYMpS6G, FfnWzoR, xuFWJcI, ZCe2x4v) | **Venture-mix + India risk**: Pay Point KGF product hai, Bot page par INR link India-block se takrata hai |
| 10-13 | Pay Point wahi plan | $59/$107/$296/$473 | PayPal NCP (Y3L7MH55ZKZ82, P84XZY2WFSTEJ, CF7VL42AT5RAU, L9MQLQ8CR9276) | Venture-mix |
| 14-19 | Rahbar Robot 7d–12m | $9–$169 (₹299–₹5,999 bhi likha) | PayPal.me/IrfanKazi750/<rakam>USD | Personal PayPal.me + INR daam — business-mail/venture alagav se takraav |

- Activation abhi manual hai (screenshot mail) — auto activation/receipt backend production par nahi (site khud kehti hai, delivery 26 Dec). **Bug #2: payment lene ka raasta khula, dene ka system manual.**
- Saaf preview mein ye sab 0 hai — sudhaar taiyaar hai, **production deploy Kabir ki final haan par ruka hai (blocker)**. Deploy hote hi Bug #1/#2 ka payment-hissa band hoga.
- Har link ka asal gateway page kholkar amount verify nahi kiya gaya (payment page par jaana = checkout shuru karne jaisa; read-only seema). Mapping site-table ke hisaab se upar hai; gateway-side amount UNVERIFIED.

## 3. Sandbox risk tests (naye, aaj bane)
- `sandbox_broker.py` + `test_phase1.py`: place/modify/cancel, stop-loss lazmi+disha, per-trade 4% risk, 25% max exposure, 8% daily-loss band, kill switch (band+block), duplicate block, disconnect par place/modify/cancel block + reconnect par cancel, withdrawal hamesha OFF.
- Result: **21/21 PASS** (`TEST-OUTPUT-PHASE1-13DEC.txt`). Mock/sandbox only — asal broker API nahi, live bilkul nahi.
- Purani suite aaj dobara chali: **570 unittest + 29 custom check = 599 PASS / 0 FAIL** (23 test file; 2 file script-mode import se atki thi, module-mode mein pass — code bug nahi, chalane ka tareeka).

## 4. Affiliate 40% prototype (naya, aaj bana)
- `affiliate.py`: unique referral code/link, India partner+payment block, click/enquiry par 0, unconfirmed/unsettled par 0, confirmed+settled par 40%, duplicate payment par double nahi, refund par clawback adjustment, duplicate refund safe. Upar ke 21 test mein 8 affiliate test shamil, sab pass.
- Production par tracking abhi nahi (site: backend pending 21 Dec) — prototype deploy haan + desh verification ke baad.

## 5. Bugs mile / theek hue
Mile: (1) "No India payment link" daava galat — 4 Razorpay INR link live. (2) Payment khula, activation manual. (3) Robot/Pay Point venture-mix Bot page par. (4) Personal PayPal.me business page par. (5) APK build version spasht nahi, phone test baaki. (6) Login Demo Mode hai, asal secure backend production par nahi.
Theek hue (preview/code mein, production par nahi): saaf preview mein payment 0; sandbox risk + affiliate prototype test-pass. Production sudhaar = deploy haan blocker.

## 6. Asal number (13 Dec)
Posts aaj naye: 0 (content pack taiyaar, publish gate neeche). Views: YouTube Short par 1 (subah ka record), likes/comments 0. Enquiries/leads: 0. Partners: 0. Confirmed sales: 0. Revenue: 0. Kuch invent nahi.

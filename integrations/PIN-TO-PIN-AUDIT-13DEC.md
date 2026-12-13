# Kabir One Bot — Pin-to-Pin Audit (13 Dec 2026, ~00:10 IST order)

Live site: https://kabir-one-bot.pages.dev (fetched 13 Dec ~00:11 IST, HTTP content read).
Source mila: `~/workspace/your_files/kabir-one-bot-live-v9-deploy/index.html` (128,119 bytes) — live content se mel khata hai.
Sudhaari copy (DEPLOY NAHI): `~/workspace/goals/kabir-one-bot/files/website-corrected-13dec/index.html`
Deploy sirf Kabir ki haan ke baad. Koi daam nahi badla, sirf ek-jaisa kiya.

## Final niyam (audit ka paimana)
Bot international only; India registration/onboarding/payment/paper/ads BAND jab tak permission + broker likhit manzoori na mile.
Bot $15/7din, $59/1mahina, $149/3, $259/6, $449/1saal. Robot $9/$15/$25/$59/$99/$169.
Risk 4%, objective 7%, capital 15–25%, max exposure 25%. LIVE band. Vaada/guarantee/tip nahi.
Public mail sirf support@kabirgrowthformula.com aur info@kabirgrowthformula.com.

## Farak list (live site par jo galat/alag hai)

### A. India Paper ₹141 — sabse bada farak (7 jagah ₹141 + kai "India paper only" line)
1. Product card + price ticker: "India Paper Trading ₹141 / 30 days" (source line 647-648) — card hataya gaya sudhaari copy mein.
2. Payment Mapping table: India Paper ₹141 Razorpay link `rzp.io/rzp/LhLmaZw` (line 557) — BLOCKED row se badla, link hataya.
3. Payment JS: exactRazorpay mein India Paper link (payClick) — hataya.
4. "India Seva — Paper Trading" poora section (line 573-574) — "India — Blocked" notice se badla.
5. Forex Brokers + Crypto sections: "India is paper trading only" (line 196, 224) — blocked wording.
6. Terms: "India mein seva paper trading... tak seemit" (line 565) — international-only blocked wording.
7. Rules & Disclaimer do jagah: "For users in India... paper trading only — ₹141" (line 584, 605/609) — blocked wording.
8. Broker sheet JS: "India is paper trading only" (line 700/706) — blocked wording.
9. Rahbar robot jawab: "India mein sirf paper trading ₹141" (line 765/771) — blocked wording.
10. Partner policy: "India shamil hoga kanooni/tax jaanch ke baad" (line 318/561) — India excluded wording.
Note: ₹141 ka Razorpay link gateway par abhi bhi zinda ho sakta hai — use Razorpay dashboard se band karna Kabir ke haath ka login/OTP kadam hai; page se link hatana kaafi nahi.

### B. Objective 7–8% — 8 jagah (final: sirf 7%)
Paper panel (285), Discipline Settings heading+list (294-295), Risk table (311, 8% = ₹80,000 wala hissa bhi), Risk Disclosure (571), Rules list (607), India Paper card (648, card ke saath gaya), robot jawab (771). Sudhaari copy mein sab 7%, 8% wala udaharan hataya.

### C. Capital per trade "10% or 15%" (line 285) — final 15–25%
Sudhaari copy mein "Capital use 15% to 25%". Discipline list mein "15% or 25%" pehle se sahi tha — dono jagah ab ek jaise.

### D. Daam jaanch — Bot/Robot/Pay Point daam final se mel khate hain
Bot $15/$59/$149/$259/$449 card + payment table dono jagah ek jaise ✓. "was" daam $20/$79/$199/$349/$599 par 25% OFF label — hisaab lagbhag sahi (25/25.3/25.1/25.8/25.0%).
Robot $9/$15/$25/$59/$99/$169 ✓ lekin saath mein ₹299/₹499/₹799/₹1,999/₹3,499/₹5,999 bhi dikhte hain aur PayPal link personal PayPal.Me hai, Razorpay pending likha hai — ₹ daam India graahak ka sanket deta hai; Kabir faisla karein ₹ rakhein ya hatayein (daam nahi badla gaya).
Pay Point ₹5,000/₹9,000/₹25,000/₹40,000 + $59/$107/$296/$473 Razorpay+PayPal — ye KGF taraf ka product Bot page par ₹ mein hai; India-bandh ke saath iska mel Kabir tay karein. Daam ek jaise hain, badle nahi gaye.
Kabir Chart: "Price — Kabir approval pending", koi link nahi ✓.

### E. Bhasha — professional English nahi hai abhi
Page Hinglish-mixed hai (headings English, andar Hindi Roman). Sudhaari copy mein rules/India hisse professional English kar diye; baaki sections (market board, partner, ambulance, demo) abhi Hinglish hain — poora English + 100+ bhasha i18n khaaka alag se taiyaar hai, deploy haan ke baad.

### F. India market board international Bot par
NSE/BSE/MCX board, Bank Nifty/Nifty level, Kabir Chart Bank Nifty, Indian F&O row — India-bandh ke bawjud India market content page par hai. Education ke roop mein rakhna hai ya hatana hai, Kabir ka faisla. Sudhaari copy mein chheda nahi.

### G. Taarikh-vaade page par
"delivery 21 Dec 2026" (partner tracking, 2 jagah), "delivery 26 Dec 2026" (backend, 4 jagah) — ye vaade page par likhe hain; poore na hon to badalna hoga. Chheda nahi, sirf report.

### H. Chhote farak / note
- "Trades per day: 4 or 8" aur "1% League Risk / day ends at 2% loss" — final niyam mein nahi, alag se likhe hain; rakhein ya hatayein Kabir tay karein.
- Ambulance 196 entries sab UNVERIFIED — Bot se alag seva, page par hai.
- Public mail sirf support@ (4 baar) aur info@ (2 baar) ✓, personal Gmail kahin nahi ✓.
- Guarantee shabd sirf manaahi mein ("no profit guaranteed") ✓. LIVE band saaf likha hai ✓. SEBI-registered nahi, saaf likha hai ✓.
- Market data "Delayed / Last Close — not live", 11 Dec 2026 — purana data board par hai, taaza karna hoga.

## App / APK / Preview
- APK (418,302 bytes) web-wrapper hai: andar sirf https://kabir-one-bot.pages.dev/ khulta hai (dex strings se verify). Isliye APK mein wahi sab farak dikhenge jo live site par hain; site sudhregi to APK apne aap sudhar jayega, naya APK nahi chahiye.
- Preview (kabir-one-bot-preview-deploy): banner mein "India: sirf Paper" aur dashboard note "Education / Paper Trading only in India" — wahi India farak. "TARGET HIT" shabd bhi hai (final shabdavali mein Objective, Target nahi). Preview sudhaara nahi gaya, sirf report.

## Sudhaari copy ki jaanch (asal ginati)
₹141 bacha: 1 (Paraguay ambulance number 141, product nahi). 7–8% bacha: 0. India Razorpay link bacha: 0.
File size 126,662 → 125,888 characters. Koi deploy nahi hua.

## Agla kadam
Kabir ki haan par: sudhaari copy deploy + live dobara jaanch; ₹141 Razorpay link Kabir ke haath se gateway par band; ₹ daam (Robot/Pay Point) aur India market board par Kabir ka faisla.

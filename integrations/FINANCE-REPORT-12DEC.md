# Central Finance & Settlement — Report (12 Dec 2026)

ChatGPT Step 106. Nauva module. Koi network, secret, asal paisa
transfer ya LIVE nahi. Standard library only. Sab in-memory
khaaka hai.

## Kya bana

- `finance.py` (naya, 614 line): `FinanceService` —
  payment_ledger se juda hua. Income ka saboot sirf ledger hai;
  yahan koi payment banta nahi. Purana koi code toda nahi gaya.
- `tests/test_finance.py` (naya): 32 test.

## Niyam jo code mein bandhe hain

- Teen project bilkul alag: KGF / HUB / BOT ke kharcha,
  commission aur settlement project ke saath bandhe hain. Ek
  project ka payment doosre project mein jud hi nahi sakta —
  Hub payment par Bot affiliate, Bot payment par Hub
  partner/commission, KGF payment par teeno, settlement mein
  project mix — sab BLOCK, test se verify.
- Income sirf payment_ledger ki VERIFIED entry se. Pending /
  failed / review payment income nahi (test mein 99 verified +
  3x500 unverified = kul bikri sirf 99). Poora refund ho chuka
  payment kul bikri mein aata hai, refund alag line mein kat-ta
  hai.
- **Teen alag number, code aur report dono mein saaf alag:**
  `kul_bikri` (verified payment ka yog), `bank_mein_aaya`
  (matched settlement se bank credit), `asal_munafa`. Test ka
  Hub udaharan: bikri 1000, bank 980, munafa -180 — teeno alag,
  koi ek doosre ka badal nahi.
- Asal munafa project-wise: KGF = net bikri - kharcha;
  BOT = net bikri - affiliate commission - kharcha;
  HUB = platform commission - partner commission - kharcha.
  Hub ki kul bikri munafa nahi hai — vendor hissa alag
  `vendor_hissa_payable` line hai.
- Hub commission slab bandha hai: Grocery/Water 10%,
  Home/Laundry/Repair 15%, Wedding/Corporate/Events 20%,
  Special up to 25% (rate saaf dena lazmi, 25 se zyada BLOCK).
  Fixed slab se alag rate BLOCK, unknown category BLOCK,
  ek payment par duplicate commission BLOCK. Vendor hissa =
  rakam - commission, saath record hota hai.
- Hub partner 25% sirf safal paid (VERIFIED) conversion par aur
  sirf 31 Jan 2027 tak — 31 Jan 23:00 IST allow, 1 Feb BLOCK
  (auto nahi, owner ki nayi manzoori lagegi). Pending payment
  aur refund ho chuke payment par partner commission BLOCK.
- Bot affiliate alag function/record (`bot_affiliate`), rate
  saaf dena lazmi, sirf BOT payment par. Hub partner se kabhi
  mix nahi hota.
- Refund par commission/vendor/partner/affiliate hissa usi
  anupaat mein ulta gina jaata hai — aadha refund to aadha
  commission, poora refund to net zero (test se verify).
- Kharcha alag record: project, rakam, currency, category.
  Duplicate expense id, unknown project, negative rakam BLOCK.
- Settlement sirf hisaab khaaka hai, asal transfer nahi:
  expected = verified - refund, bank = gateway - fee hona
  chahiye. Mismatch par REVIEW (WAIT) aur bank wala number tab
  tak report mein nahi gina jaata; sudhre number
  `recheck_settlement` se dobara milaane par matched hota hai.
  Duplicate settlement id aur ek payment ka doosra settlement
  BLOCK. Currency mix aur pending payment settlement BLOCK.
- Roz ka hisaab `daily_report(day)`: project-wise aur
  currency-wise alag (INR/USD kabhi ek yog nahi), IST din ke
  hisaab se. Jis din/project mein kuch nahi, wahan currency
  suchi khali aur activity_count saaf zero. Galat din par error.
  `project_summary` / `summary` kul hisaab dete hain, teenon
  project kabhi ek saath nahi ghulte.
- Audit: har kharcha/commission/settlement badlav ka record;
  secret audit mein kabhi nahi (test se verify).

## Test — asal number

- Naye test: **32 PASS / 0 FAIL**
  (`python3 -m unittest integrations.tests.test_finance`)
  - Slab (grocery 10/vendor 90, repair 15, wedding 20, fixed
    slab alag rate block, special 25 allow / 26 block / bina
    rate block, unknown category, duplicate), partner/affiliate
    (25% paid conversion, 31 Jan allow / 1 Feb block, pending
    block, refunded block, teenon mix raaste block, Bot
    affiliate alag), income/report (sirf verified, teen number
    alag Hub udaharan, KGF/BOT munafa, refund par commission
    ulta, project alag kharcha, zero din zero report, din alag
    hisaab alag, galat din error, expense duplicate/unknown),
    settlement (matched bank number, mismatch review + bank
    nahi gina, recheck matched, duplicate id/payment block,
    project/currency mix block, refund katkar expected,
    pending block, audit secret nahi).
- Poora suite: **335 test chale, 334 PASS, 1 ERROR**
  (`python3 -m unittest discover -s integrations/tests`)
  - Woh 1 ERROR purana loader ERROR hai, is module se pehle ka:
    `test_subscription_backend` unittest class nahi, script-style
    check hai, isiliye discover use load nahi kar pata. Seedha
    chalane par woh **29 PASS / 0 FAIL** deta hai. Alag se likha
    hai, chhupaya nahi.
- Baseline is module se pehle: 303 test (302 PASS, wahi 1 loader
  ERROR). Matlab 32 naye test jude, koi purana test toota nahi.

## Sachchai / seema

- Ye in-memory khaaka hai; asal database, server, gateway
  settlement file aur bank statement milaan abhi nahi — woh
  server/gateway phase ka kaam hai, Kabir ke haath ke login/OTP
  ke saath. Settlement record se koi paisa kahin nahi jaata.
- Commission/partner/affiliate record sirf hisaab hai; asal
  bhugtaan (vendor/partner/affiliate ko paisa) is module mein
  nahi hota, woh manzoori + gateway phase mein hoga.
- Customer, lead, sale, income asal 0 hain; mock KE sirf test
  ke liye hai, Bot India band aur LIVE DISABLED barkarar hai.

## Agla kadam

ChatGPT Step 107 ka module — jo woh de, usi kram mein; asal
gateway/bank jod Kabir ke haath ke login/OTP ke baad hi.

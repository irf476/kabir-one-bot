# Payment Ledger Report — 12 Dec 2026 (paanchva module, ChatGPT Step 102)

Central Payment Ledger + webhook verification + reconciliation asal
code mein lag gaya, audit record ke saath. Sab in-memory/mock hai:
asal gateway call nahi, asal payment nahi, koi network/secret nahi,
LIVE DISABLED, standard library only.

## Kya bana

### `payment_ledger.py` (naya, 448 line)
- KGF, HUB, BOT teenon ke hisaab ALAG ek hi ledger mein. Har entry:
  order id, payment id, amount, currency, project, status
  (verified / pending / failed / refunded / review), customer,
  country, samay (created/updated).
- Order pehle `register_order` se bandhta hai (amount, currency,
  project, commission rate order par bandha). Country gate har
  project par lazmi; country sirf server/KYC record se,
  client_claim BLOCK. BOT+India order aur payment entry dono BLOCK;
  default gate (permitted list khali) par Bot kahin ALLOW nahi.
- Duplicate payment id dobara entry BLOCK (idempotent): wahi payload
  phir aaye to purani entry hi jawab, nayi entry nahi; alag
  amount/order ke saath aaye to conflict BLOCK aur purani entry
  badalti nahi.
- Amount / currency / project mismatch ya unknown order par entry
  VERIFIED nahi, REVIEW mein jati hai, wajah ke saath.
- Webhook signature verification (`verify_webhook_signature` +
  `handle_webhook`): HMAC-SHA256, `hmac.compare_digest`, secret
  sirf parameter se — kabhi store/log nahi. Galat signature ya
  badla hua body = BLOCK, entry banti hi nahi. VERIFIED sirf sahi
  signature se banta hai; payload/body ka `verified=True` field
  padha hi nahi jata, manual raaste par verified daava REVIEW ban
  jata hai.
- Subscription activation (`activate_subscription`) sirf VERIFIED
  ledger entry se, sirf BOT project se; request body ka
  `body_verified=True` jaan-boojh kar nazarandaaz hai. Amount,
  currency, customer aur country entry/order se aate hain, body se
  nahi. Subscription service ka apna country gate bhi phir chalta
  hai.
- Refund sirf asal VERIFIED payment se juda hota hai
  (`linked_payment_id`), bache hue amount se zyada refund BLOCK,
  duplicate refund id BLOCK, partial refund par status verified
  rahta hai, poora refund par refunded. Refund par commission ulta
  record banta hai (negative commission reversal entry, order par
  bandhe rate se — jaise Hub 15% slab par ₹1,000 refund = −₹150).
- Reconciliation project-wise: verified count/total, pending/failed
  count, review suchi, refund total, net total, commission net.
  Project na diya to teenon ke hisse alag-alag milte hain, ghulte
  nahi.
- Audit log: har ledger badlav ka record — order_registered,
  order_blocked, payment_recorded, payment_blocked_country,
  duplicate_payment_blocked, webhook_signature_blocked,
  webhook_payload_blocked, refund_recorded,
  duplicate_refund_blocked, subscription_activation_attempt —
  payment/order/project, purana-naya status, wajah aur samay ke
  saath. Secret, signature aur raw body audit mein kabhi nahi
  (test se sabit).

## Test number (asal, 12 Dec raat chalaya gaya)
- Naye test: **30 PASS / 0 FAIL**
  (`python3 -m unittest integrations.tests.test_payment_ledger`)
  - Order registry + country gate (KGF/HUB India allow, BOT+India
    block, default gate block, client_claim block), sahi/galat/
    badla-body signature, body `verified=True` nazarandaaz,
    pending/failed status, amount/currency/project mismatch review,
    duplicate idempotent + conflict, activation sirf verified se,
    refund + commission reversal + partial/over/duplicate refund,
    teen-project reconciliation alag, audit secret-bina.
- Poora suite: **202 test chale, 201 PASS, 1 ERROR**
  (`python3 -m unittest discover -s integrations/tests`)
  - Woh 1 ERROR purana loader ERROR hai, is module se pehle ka:
    `test_subscription_backend` unittest class nahi, script-style
    check hai, isiliye discover use load nahi kar pata. Seedha
    chalane par woh **29 PASS / 0 FAIL** deta hai. Alag se likha
    hai, chhupaya nahi.
- Baseline is module se pehle: 172 test (171 PASS, wahi 1 loader
  ERROR). Matlab 30 naye test jude, koi purana test toota nahi.

## Sachchai / seema
- Ye in-memory khaaka hai; asal database, server, HTTPS endpoint aur
  asal Razorpay/PayPal webhook abhi jode nahi gaye — woh server
  phase ka kaam hai, Kabir ke haath ke login/OTP ke saath.
- Mock permitted KE aur nakli test secret sirf test ke liye hain;
  asal permitted list khali hai, asal payment/lead/customer 0 hai,
  LIVE har jagah DISABLED hai.
- Customer ka paisa Bot ke paas nahi aata; ye ledger sirf
  subscription payment ka record hai, broker funds ka nahi.

## Agla kadam
Chhatha module: audit log + security monitoring ko auth/backend
faislon se jodna (Step 74/53 wala hissa), ya ChatGPT Step 103 jo
aaye usi kram se — har kadam test ke saath, LIVE band rakhkar.

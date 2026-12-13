# Order Engine Report — 12 Dec 2026 (ChatGPT Step 103)

Chhatha module: Central Order + Booking + Subscription Entitlement.
File: `order_engine.py` + `tests/test_order_engine.py`.
Standard library only. Koi network, koi secret, koi asal payment,
koi LIVE nahi. Ye in-memory khaaka hai.

## Kya bana

- **Teen alag workflow:**
  - KGF (education access): CONFIRMED -> COMPLETED; vendor ASSIGNED
    mana hai.
  - HUB (service booking): CONFIRMED -> ASSIGNED (assignee lazmi)
    -> IN_PROGRESS -> COMPLETED; seedha COMPLETED mana hai.
  - BOT (subscription): CONFIRMED -> IN_PROGRESS -> COMPLETED;
    vendor ASSIGNED mana hai.
- **Das order states:** NEW, PAYMENT_PENDING, PAYMENT_REVIEW,
  CONFIRMED, ASSIGNED, IN_PROGRESS, COMPLETED, CANCELLED,
  REFUND_PENDING, REFUNDED. Galat badlav BLOCK, state waisa ka
  waisa. CANCELLED/REFUNDED terminal hain. Cancel sirf
  bina-confirm order ka; paid order refund raaste se jata hai.
- **Confirm sirf ledger VERIFIED se:** entry wahi order, wahi
  project, wahi amount/currency, wahi customer honi chahiye.
  Body ka `verified=True` jaan-boojh kar nazarandaaz hai, generic
  transition se CONFIRMED/REFUNDED kabhi nahi banta. Pending
  payment par WAIT (PAYMENT_PENDING), review par WAIT
  (PAYMENT_REVIEW), failed/gayab/doosre order ke payment par BLOCK.
  NEW se seedha confirm bhi BLOCK — pehle begin_payment lazmi hai.
- **Country gate:** BOT+India order banta hi nahi, unknown country
  BLOCK, client_claim source BLOCK (KGF India par bhi). KGF/HUB
  India pehle jaisa ALLOW. Default gate par Bot kahin ALLOW nahi;
  mock permitted KE sirf test mein. Confirm par gate dobara
  jaancha jata hai. Engine aur ledger ka gate ek hi hai, order
  bante hi ledger mein bandh jata hai.
- **Entitlement:** access sirf CONFIRMED (ya uske aage ke) order +
  abhi bhi VERIFIED, bina-refund ledger entry se. Default expiry
  KGF/BOT 30 din, HUB booking par expiry nahi; confirm par din
  badle ja sakte hain. Expiry ke baad access band, REFUND_PENDING
  par band, ledger mein partial/full refund record hote hi band
  (order state badle bina bhi). Doosre customer/project ka order
  access nahi deta.
- **Refund:** request_refund -> REFUND_PENDING; REFUNDED sirf
  ledger ki refund entry se, wahi order/payment se judi hui.
  Bina saboot BLOCK.
- **Duplicate order id idempotent:** wahi detail phir aaye to
  purana order hi jawab, nayi entry nahi; alag detail par
  conflict BLOCK, purana order badalta nahi. Confirm bhi wahi
  payment par idempotent hai, doosra payment BLOCK.
- **Audit:** har badlav aur har blocked koshish ka record
  (event, order, project, purana/naya state, wajah, samay).
  Secret is module mein aata hi nahi.

## Test number (asal, 12 Dec raat chalaya gaya)

- Naye test: **31 PASS / 0 FAIL**
  (`python3 -m unittest integrations.tests.test_order_engine`)
  - Country gate (KGF/HUB India allow, BOT+India/unknown/
    client_claim/default-gate block), duplicate idempotent +
    conflict, galat transition block, teen workflow alag,
    confirm sirf verified se (body verified nazarandaaz, pending/
    review WAIT, doosre order ka payment block), entitlement
    expiry/refund/partial-refund par band, audit secret bina.
- Poora suite: **233 test chale, 232 PASS, 1 ERROR**
  (`python3 -m unittest discover -s integrations/tests`)
  - Woh 1 ERROR purana loader ERROR hai, is module se pehle ka:
    `test_subscription_backend` unittest class nahi, script-style
    check hai, isiliye discover use load nahi kar pata. Seedha
    chalane par woh **29 PASS / 0 FAIL** deta hai. Alag se likha
    hai, chhupaya nahi.
- Baseline is module se pehle: 202 test (201 PASS, wahi 1 loader
  ERROR). Matlab 31 naye test jude, koi purana test toota nahi.

## Sachchai / seema

- Ye in-memory khaaka hai; asal database, server, HTTPS endpoint
  aur asal Razorpay/PayPal jod abhi nahi — woh server phase ka
  kaam hai, Kabir ke haath ke login/OTP ke saath.
- Entitlement abhi order ke andar hai; subscription.py ke plan
  activation se iska jod agle module mein hoga, taaki access ek
  hi jagah se bandhe.
- Mock permitted KE aur nakli test secret sirf test ke liye hain;
  asal permitted list khali hai, asal order/payment/customer 0
  hai, Bot India band hai, LIVE har jagah DISABLED hai.
- Customer ka paisa Bot ke paas nahi aata; ye order sirf
  subscription/booking ka record hai, broker funds ka nahi.

## Agla kadam

ChatGPT Step 104 jo aaye usi kram se — har kadam test ke saath,
LIVE band rakhkar. Sujhaav: entitlement ko subscription.py plan
activation se jodna, taaki CONFIRMED order se hi plan khule aur
expiry/refund par wahi band ho.

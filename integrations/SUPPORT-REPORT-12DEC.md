# Customer Support + Complaint + Refund Dispute — Report (12 Dec 2026)

ChatGPT Step 105. Aathva module. Koi network, secret, asal refund,
asal message ya LIVE nahi. Standard library only. Sab in-memory
khaaka hai.

## Kya bana

- `support.py` (naya, 622 line): `SupportService` — payment_ledger,
  notifications aur auth RBAC se juda hua. Purana koi code toda
  nahi gaya.
- `tests/test_support.py` (naya): 37 test.

## Niyam jo code mein bandhe hain

- Teen project alag: KGF / HUB / BOT ke ticket, refund aur record
  project ke saath bandhe hain. Ek project ka payment doosre
  project ke ticket par jud hi nahi sakta.
- Ticket states aath: TICKET_CREATED, ACKNOWLEDGED, ASSIGNED,
  INVESTIGATING, ACTION_REQUIRED, RESOLVED, CLOSED, REOPENED.
  Sirf allowed raaste se badlav hota hai; galat badlav (jaise
  CREATED -> RESOLVED, CLOSED -> INVESTIGATING) BLOCK aur state
  waisi ki waisi rahti hai.
- Har ticket ki unique id (`SUP-KGF-000001` jaisi), project,
  customer, category, aur jab ho to order/payment ka jod. Payment
  jod sirf ledger mein maujood entry se, project/customer/order
  mel khana lazmi.
- Ticket ka kaam staff role se bandha hai (auth RBAC
  `customer.support`: OWNER/ADMIN/SUPPORT). DEVELOPER/AUDITOR
  ticket nahi chala sakte. Customer sirf apna ticket REOPEN kar
  sakta hai, doosre ka nahi.
- Refund sirf payment_ledger ki VERIFIED entry se juda hai.
  Pending/failed/review payment par refund BLOCK, bina payment
  jod ke refund BLOCK. Rakam asal payment ke bache hue hisse se
  zyada kabhi nahi (partial refund ke baad seema bacha hua hissa
  hi hai). Duplicate refund BLOCK: wahi refund id dobara nahi,
  ek ticket par doosra pending refund nahi, approve ho chuke
  refund par dobara faisla nahi.
- Refund approve/reject sirf OWNER/ADMIN (auth RBAC
  `refund.process`). SUPPORT refund approve NAHI kar sakta —
  test mein SUPPORT/DEVELOPER/AUDITOR/CUSTOMER chaaron BLOCK
  hue aur refund pending raha, ledger mein kuch nahi badla.
  Approve par ledger mein asal refund record banta hai
  (commission reversal samet); asal paisa gateway phase mein
  jayega, yahan koi gateway call nahi.
- Shikayat ka jawab sirf approved template se queue hota hai
  (notifications ka `{project}_support_update`, transactional,
  isliye marketing consent nahi lagta). Jawab mein vaada /
  guaranteed profit / buy-sell tip wala shabd aaye to BLOCK;
  "profit ki guarantee nahi" jaisa imaandaar disclaimer chalta
  hai. RESOLVED/CLOSED ticket par jawab band, pehle reopen.
  Asal bhejna nahi hota — sirf queue record.
- Samay seema: pehla jawab 4 ghante, hal 72 ghante ka target
  ticket banne par bandh jaata hai (badla ja sakta hai).
  `check_sla()` der par alert record banata hai, ek ticket par
  ek kism ka alert ek hi baar. Samay par jawab/hal ho to alert
  nahi banta. Reopen par hal ka naya target bandhta hai.
- Audit: har badlav ka record — ticket, project, actor role,
  purani/nayi state, wajah, samay. Shikayat ka text, jawab ka
  text ya secret audit mein kabhi nahi aata (test se verify).
- `summary()` project-wise ginti deta hai; teenon kabhi ek
  saath nahi ghulte.

## Test — asal number

- Naye test: **37 PASS / 0 FAIL**
  (`python3 -m unittest integrations.tests.test_support`)
  - Ticket (unique id + SLA target, teen project alag, galat
    project/customer/subject/category block, payment jod unknown/
    doosra project/doosra customer/order mismatch block, bina
    payment ticket), state machine (poora sahi raasta, galat
    badlav block, CLOSED -> reopen, unknown state/ticket,
    DEVELOPER/AUDITOR/CUSTOMER block, OWNER/ADMIN/SUPPORT allow,
    customer apna reopen / doosra block, assign + reassign,
    resolved assign block), jawab (approved template queue,
    vaada block, disclaimer allow, developer block, closed
    block), refund (maang + ADMIN approve + ledger record,
    OWNER approve, SUPPORT samet chaar role approve block,
    reject role bandish, rakam zyada/zero/galat block, partial
    ke baad bacha hua seema, duplicate pending/id block, bina
    payment block, pending payment block, developer maang
    block, dobara approve block), SLA/audit (der alert ek baar,
    samay par alert nahi, audit mein text/secret nahi).
- Poora suite: **303 test chale, 302 PASS, 1 ERROR**
  (`python3 -m unittest discover -s integrations/tests`)
  - Woh 1 ERROR purana loader ERROR hai, is module se pehle ka:
    `test_subscription_backend` unittest class nahi, script-style
    check hai, isiliye discover use load nahi kar pata. Seedha
    chalane par woh **29 PASS / 0 FAIL** deta hai. Alag se likha
    hai, chhupaya nahi.
- Baseline is module se pehle: 266 test (265 PASS, wahi 1 loader
  ERROR). Matlab 37 naye test jude, koi purana test toota nahi.

## Sachchai / seema

- Ye in-memory khaaka hai; asal database, server, HTTPS endpoint
  aur asal WhatsApp/email/SMS channel abhi nahi — woh server
  phase ka kaam hai, Kabir ke haath ke login/OTP ke saath.
- Refund approve par sirf ledger record banta hai; asal paisa
  customer ko gateway se bhejna server/gateway phase mein hoga,
  tab bhi yahi jaanch (VERIFIED entry, seema, OWNER/ADMIN)
  dobara hogi.
- Customer, lead, sale, shikayat asal 0 hain; mock KE sirf test
  ke liye hai, Bot India band aur LIVE DISABLED barkarar hai.

## Agla kadam

ChatGPT Step 106 ka module — jo woh de, usi kram mein; asal
channel/server jod Kabir ke haath ke login/OTP ke baad hi.

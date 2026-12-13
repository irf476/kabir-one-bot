# Notification + Customer Communication + Follow-up — Report (12 Dec 2026)

ChatGPT Step 104. Saatva module. Koi network, secret, asal message,
payment ya LIVE nahi. Standard library only. Sab in-memory khaaka hai.

## Kya bana

- `notifications.py` (naya): `NotificationService` +
  `EntitlementBridge`.
- `subscription.py` mein sirf jod (purana toda nahi):
  `expire()` method, aur `status()` ab refunded ko expired nahi
  dikhata.
- `tests/test_notifications.py` (naya): 33 test.

## Niyam jo code mein bandhe hain

- Teen project alag: template, consent aur record KGF / HUB / BOT
  ke saath bandhe hain. Ek project ka template ya consent doosre
  project par nahi chalta.
- Message sirf approved template se banta hai; free-text body ka
  raasta hi nahi (sirf template_id + params). Har project ke 6
  approved template taiyaar hain: order confirm, payment mila,
  support update, expiry reminder, enquiry follow-up, offer update.
- Vaada / guaranteed profit / buy-sell tip wala template register
  bhi nahi hota; params mein wahi shabd ghusaaye jaayein to queue
  BLOCK. "Profit ki guarantee nahi" jaisa imaandaar disclaimer
  BLOCK nahi hota.
- Marketing aur follow-up ke liye customer consent lazmi; bina
  consent BLOCK. Transactional (order / payment / support / expiry)
  alag hai, us par marketing consent nahi lagta.
- BOT + India ko Bot marketing/follow-up hamesha BLOCK. Marketing
  par country gate (ADS) bhi hai: BOT sirf verified permitted desh
  mein (asal list aaj khali, isliye asal mein sab BLOCK), KGF/HUB
  India ya country-reviewed desh mein.
- Follow-up seemit: ek enquiry par zyada se zyada 3 (1, 3, 7 din
  par), dobara schedule idempotent. Customer mana kare (opt-out)
  to queued marketing/follow-up turant band (blocked); bhejne se
  pehle consent dobara jaancha jaata hai.
- Spam rok code mein: ek customer ko ek project se ek din mein
  marketing+follow-up zyada se zyada 2, transactional zyada se
  zyada 10 (seema scheduled din par lagti hai).
- Har koshish ka record: message id, project, customer, template,
  category, desh, enquiry, samay (bana/scheduled/bheja), status
  (queued / sent / failed / blocked) aur wajah. BLOCK par bhi
  record banta hai.
- Asal bhejna nahi hota: `dispatch_due()` sirf queue khaaka hai,
  due record ko sent/failed mark karta hai, koi network nahi.
  Asal channel (WhatsApp/email/SMS) server phase mein judega.

## Entitlement jod (pichle module ka pending kaam poora)

- `EntitlementBridge.activate_from_order()`: subscription plan
  sirf CONFIRMED order se khulta hai — order ka `check_access`
  ALLOW hona lazmi hai (CONFIRMED state, ledger VERIFIED payment,
  expiry baaki, refund nahi). Caller ka verified daava nahi aata.
  KGF/HUB order se Bot plan nahi khulta; amount plan daam se mel
  na khaaye to activation BLOCK; dobara activate idempotent.
- `sync_from_order()`: refund (pending ya ho chuka) par
  subscription radd, order entitlement expiry par subscription
  band (expired), warna chalu. LIVE phir bhi DISABLED hai.

## Test — asal number

- Naye test: **33 PASS / 0 FAIL**
  (`python3 -m unittest integrations.tests.test_notifications`)
  - Template (approved queue, free-text/unknown block, project
    mismatch, unapproved block, guaranteed-profit aur buy-sell-tip
    register block, disclaimer allow, param vaada block, adhoore
    param block), consent (bina consent marketing block, consent
    ke baad allow, consent project-alag, transactional alag,
    BOT+India block, default-gate block / mock-KE allow, opt-out
    turant band), spam/follow-up (din seema 2 aur 10, follow-up
    3 seemit offsets, idempotent, bina consent block, opt-out/
    stop band, dispatch sent/failed, record fields), entitlement
    (CONFIRMED se plan khula, unconfirmed band, KGF order band,
    idempotent, amount mismatch band, expiry par band, refund
    par radd).
- Poora suite: **266 test chale, 265 PASS, 1 ERROR**
  (`python3 -m unittest discover -s integrations/tests`)
  - Woh 1 ERROR purana loader ERROR hai, is module se pehle ka:
    `test_subscription_backend` unittest class nahi, script-style
    check hai, isiliye discover use load nahi kar pata. Seedha
    chalane par woh **29 PASS / 0 FAIL** deta hai. Alag se likha
    hai, chhupaya nahi.
- Baseline is module se pehle: 233 test (232 PASS, wahi 1 loader
  ERROR). Matlab 33 naye test jude, koi purana test toota nahi.

## Sachchai / seema

- Ye in-memory khaaka hai; asal database, server, HTTPS endpoint
  aur asal WhatsApp/email/SMS channel abhi nahi — woh server phase
  ka kaam hai, Kabir ke haath ke login/OTP ke saath.
- Consent abhi code ke andar darj hota hai; asal form/website se
  consent lena aur STOP jawab padhna channel judne par hoga.
- Bot asal permitted desh list aaj bhi khali hai, isliye Bot
  marketing asal mein har desh mein BLOCK hai; mock KE sirf test
  ke liye hai. Customer, lead, sale asal 0 hain.

## Agla kadam

ChatGPT Step 105 ka module — jo woh de, usi kram mein; asal
channel/server jod Kabir ke haath ke login/OTP ke baad hi.

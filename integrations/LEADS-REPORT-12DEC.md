# Lead Funnel Backend Khaaka — Report (12 Dec 2026)

Terahva module. Enquiry se paid customer tak ka raasta code mein
bandha hai. Ye in-memory khaaka hai: asal form, database, server
aur message bhejna alag phase hai. Koi network, koi secret, koi
asal lead, koi asal message, koi asal payment nahi, LIVE isse
nahi khulta. Standard library only.

## Files

- `leads.py` (naya, 584 line) — `LeadService`, country gate +
  payment_ledger + notifications se juda, order_engine optional.
  Purana code toda nahi gaya.
- `tests/test_leads.py` (naya, 431 line) — 35 test, sab mock.

## Kya bandha hai

- **Enquiry record:** project (KGF/HUB/BOT alag), naam, sampark
  (email/phone saaf roop mein), desh sirf server/KYC record se,
  UTM source/medium/campaign (saaf chhote akshar, galat UTM
  BLOCK), interest, samay, sthiti — NEW, CONTACTED, QUALIFIED,
  DEMO, PAID, LOST. Galat badlav BLOCK, sthiti wahi rehti hai.
- **Country gate (ENQUIRY):** BOT+India lead BLOCK, unknown
  country BLOCK, `client_claim` BLOCK. Default gate par Bot
  kahin ALLOW nahi (permitted list aaj khali hai, mock KE sirf
  test mein). KGF/HUB India ALLOW, worldwide country-review
  tak WAIT — lead record nahi banta.
- **Duplicate pehchan:** wahi project + wahi sampark + wahi
  interest ki khuli enquiry 30 din ke andar dobara aaye to nayi
  lead nahi banti, purani lead hi jawab hai (idempotent).
  Email ke bade/chhote akshar ek hi sampark maane jaate hain.
  Alag interest = alag enquiry; LOST ke baad nayi enquiry banti
  hai. Duplicate lead id wahi detail par idempotent, alag
  detail par conflict BLOCK.
- **Spam rok:** ek sampark se ek project mein 24 ghante mein
  zyada se zyada 3 enquiry, chauthi BLOCK. **Honeypot khaaka:**
  chhupa field bhara ho ya form 2 second se kam mein bhara gaya
  ho to spam maan kar BLOCK, lead record nahi banta.
- **Marketing consent alag:** enquiry dena marketing consent
  nahi hai. Consent alag se diya jaye tabhi darj hota hai aur
  notifications module mein bhi wahi consent bandhta hai.
  Opt-out par queued follow-up turant band.
- **PAID sirf verified payment se:** `mark_paid()` sirf
  payment_ledger ki VERIFIED entry se PAID banata hai — wahi
  project, wahi order, customer mel, poora refund na hua ho.
  Body ka `verified=True`/`paid=True` daava padha hi nahi jata;
  pending payment par WAIT, jhootha PAID BLOCK, refunded
  payment BLOCK, doosre project ka payment BLOCK. Generic
  transition se PAID kabhi nahi banta. Order engine diya gaya
  ho to order CONFIRMED (ya aage) hona bhi lazmi hai. PAID
  dobara wahi payment par idempotent, alag payment conflict
  BLOCK. PAID/LOST par follow-up band.
- **Follow-up:** notifications module se judkar seemit 1/3/7 din
  ke follow-up, approved template, consent lazmi, BOT+India
  marketing BLOCK wahi jaanch ke saath. Asal bhejna nahi hota,
  sirf queue khaaka hai.
- **Vaada rok:** naam/interest mein guaranteed-profit/tip wala
  shabd ho to enquiry BLOCK (notifications ki wahi suchi).
- **Privacy:** public record mein sampark masked
  (`as***@example.com`, `***3210`); audit log mein naam/sampark
  kabhi nahi, sirf lead id/project/sthiti/wajah.
- **Asal number report:** `report()` project-wise enquiry,
  sthiti-wise ginati, demo tak pahunchi lead, PAID lead, lost,
  open, marketing consent ginati, UTM source ginati aur paid
  rate deta hai. Zero hai to saaf zero — aaj asal enquiry,
  demo aur paid teeno **0** hain, code yahi dikhayega.

## Test asal number (chalakar verify)

- Naye: **35 PASS / 0 FAIL**
  (`python3 -m unittest integrations.tests.test_leads`)
- Poora suite: **461 chale, 460 PASS, 1 ERROR**
  (`python3 -m unittest discover -s integrations/tests`)
- Woh 1 ERROR purana loader ERROR hai:
  `test_subscription_backend` unittest class nahi, script-style
  hai; seedha chalane par **29 PASS / 0 FAIL**. Baseline 426 tha,
  35 naye jude, koi purana test toota nahi.

## Sachchai / seema

- Asal lead, demo, paid customer aaj **0** hain. Ye khaaka asal
  form/server/database se juda nahi hai; Turnstile jaisi asal
  bot-jaanch, rate-limit IP par, aur lead ka asal bhejna/
  follow-up channel server phase mein judega, Kabir ke haath ke
  login/OTP ke baad hi.
- Bot desh anumati asal mein kisi desh ki mili nahi hai; mock
  KE sirf test ke liye hai. India paper OFF + LIVE OFF barkarar.

## Agla kadam

ChatGPT ke agle step ka module usi kram mein; asal form/server
jod Kabir ki likhit manzoori aur haath ke login/OTP ke baad hi.

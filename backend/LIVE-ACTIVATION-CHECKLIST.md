# Broker Integration & Live Activation Checklist

Live tabhi khulega jab HAR box tick ho. Ek bhi baaki = live band.
Code ka LiveGate yahi teen taale enforce karta hai.

## Desh (har desh alag; pehla Kenya)
- [ ] Regulator aur product permission ka likhit pramaan
- [ ] Broker/exchange licence verify
- [ ] KYC, payment, advertising rules ka record
- [ ] Kanooni raay (legal opinion) file par
- [ ] ApprovalRecord poora → country VERIFIED (India kabhi nahi)

## Broker
- [ ] Broker ki **likhit** API/auto-trading permission (letter/email
      record, sirf sales baat nahi)
- [ ] OAuth/API scopes: trade+read sirf; **withdrawal scope nahi**
- [ ] Sandbox/test account par place/modify/cancel/SL/TP/kill test
- [ ] Rate limit, order status, execution confirmation verify
- [ ] Disconnect/duplicate/failed order vyavhaar broker sandbox par test

## Software
- [ ] Asal adapter BrokerAdapter interface par + uske test PASS
- [ ] KMS/Fernet encryptor live; plaintext credential kahin nahi
- [ ] Customer consent flow + kabhi-bhi-stop live verify
- [ ] Risk settings Owner dashboard se control verify (7%/4% default)
- [ ] Monitoring, audit log, backup/restore drill PASS

## Owner
- [ ] Owner live-activation approval (likhit, desh+broker naam ke saath)
- [ ] Chhota pilot: seemit customer, seemit rakam, roz review
- [ ] Kill switch drill asal account par (band karke dikhana)

## Aaj ki sthiti (13 Dec 2026)
VERIFIED desh: 0. Kenya PENDING (Pepperstone ack only, IC Markets
jawab 0, Clay & Associates jawab baaki). Broker likhit permission: 0.
Owner live approval: nahi diya gaya (aur abhi maanga bhi nahi jayega
jab tak upar ke pramaan na hon). India: BLOCKED.

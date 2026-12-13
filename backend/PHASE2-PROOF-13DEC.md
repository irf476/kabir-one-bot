# Kabir One Bot — Phase 2 Live Engine Proof (13 Dec 2026)

## Kya bana (asal code, 1,419 line, git commit 4451f90)
Repo: `files/live-engine/` — purane `integrations/` (21 module) aur
Phase 1 sandbox ko design-aadhaar bana kar, duplicate bina.
- `config.py`: RiskConfig default **Risk 7% / Profit target 4%**
  (purana 4%/7% config se wapas ho sakta hai, note code mein);
  CountryRegistry IN BLOCKED hard, KE PENDING, baaki OFF;
  ApprovalRecord schema; LiveGate teen-taala.
- `broker.py`: BrokerAdapter interface (OAuth abstraction, market
  data, place/modify/cancel, positions, history, status), working
  SandboxAdapter, LiveBrokerAdapter hard gate. Withdrawal method
  hai hi nahi, withdrawal scope reject.
- `risk.py`: sizing = risk budget ÷ SL distance, exposure cap 25%,
  daily-loss 8%, drawdown 20%, 4% target price. 7% seedhi exposure
  nahi (test se saabit: 100k balance, SL 40 door → qty 12.5,
  exposure 25k cap, asal risk 500).
- `engine.py`: signal→consent/auto/kill→risk→idempotent order→
  SL/TP auto-exit, disconnect UNKNOWN (resend band), reconcile,
  customer stop, kill switch positions band karke confirm.
- `store.py`: SQLite schema, India registration block, pbkdf2,
  Vault fail-closed (encryptor bina credential store band;
  ciphertext-only test pass). `cryptography` library machine par
  nahi — production KMS/Fernet checklist mein.
- `dashboard.py`: customer/admin local HTTP prototype, HTTP
  roundtrip test pass (state, admin risk badlav, HTML).

## Test numbers (TEST-OUTPUT-PHASE2-13DEC.txt)
- Naye: **30/30 PASS** (country gate, India hard block flags ke
  bawjood, teen-taala, risk sizing, SL/TP exit, duplicate,
  disconnect, kill, modify/cancel, vault, dashboard HTTP).
- Demo: sandbox order FILLED qty 12.5, SL exit par balance
  100,000 → 99,437.50; live gate KE/IN dono BAND karan ke saath.
- Purani suite: Phase 1 **21/21 PASS**; integrations **570
  unittest PASS** + script-mode file 29 PASS (1 loader error
  pre-existing script-mode, purana code chhua nahi gaya).

## BLOCKED (pramaan ke saath)
1. **Live trading**: VERIFIED desh 0, broker likhit permission 0,
   Owner live approval nahi — gate code mein band hai, yahi sahi hai.
2. **Asal broker adapter**: broker chune/permission bina asal API
   integration ka daava nahi; interface + sandbox taiyaar hai.
3. **APK naya build**: machine par java/gradle/adb/Android SDK nahi
   (`which` khaali, ANDROID_HOME khaali). Purana APK 418,302 bytes,
   SHA-256 87031a9f…44ad1 verify; phone test Kabir ke haath.
4. **Credential encryption production**: `cryptography` library
   nahi; Vault fail-closed hai, KMS/Fernet deploy checklist mein.

## Kabir ke haath ka consolidated kadam
1. Saaf website production deploy ki final haan (Phase 1 blocker,
   India payment-link risk wahi band karega).
2. APK phone install/login/button test.
3. Broker/vakil likhit jawab ka intezaar (4–5 working din baad
   follow-up) — live approval abhi maangna hi nahi hai.

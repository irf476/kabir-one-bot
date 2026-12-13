# Deployment & Backup Instructions

## Aaj ki sthiti
Local/sandbox only. Production deploy, asal broker connection aur live
activation — teeno Owner approval + broker likhit permission + desh
kanooni manzoori ke baad hi. Kharcha wala server/subscription Owner
haan bina nahi.

## Local chalana
1. Python 3.12+, koi external dependency nahi (stdlib only).
2. `python3 demo_sandbox.py` — sandbox end-to-end proof.
3. `python3 -m unittest discover -s tests` — 30 test.
4. Dashboard: `DashboardService` + `serve()` (127.0.0.1, local only).

## Production jaane se pehle (checklist LIVE-ACTIVATION-CHECKLIST.md)
- `cryptography` (Fernet) ya cloud KMS encryptor Vault mein lagana;
  bina iske credential store fail-closed band rahega.
- Asal broker adapter `BrokerAdapter` interface par likhna, pehle
  broker ke sandbox/test account par poora test.
- Database SQLite se managed Postgres par, TLS, rate-limit, session
  security, CSRF/CORS, backup/restore drill.
- Secrets sirf secret manager/env se; code/log/chat mein kabhi nahi.

## Backup
- Code: ye git repo (commit history). Remote push Owner ke account/
  haan par hi.
- Database: roz encrypted backup, restore test mahine mein ek baar.
- Approval records (broker letter, legal opinion) audit vault mein,
  do copy alag jagah.
- Rollback: pichhla git tag + DB snapshot; live gate band karke
  pehle naye order roko, phir rollback.

# PWA Report — 12 Dec 2026 (baarahva module)

## Sthiti
- PWA files **taiyaar** hain, **deploy NAHI hua**.
- **Deploy sirf Kabir ki haan ke baad hi hoga.** Bina haan website par kuch nahi lagega.
- Koi network call, secret, payment ya LIVE is kaam mein nahi hai.

## Files — `~/workspace/goals/kabir-one-bot/files/pwa/`
| File | Kaam |
|---|---|
| `manifest.webmanifest` | Naam "Kabir One Bot", deep blue theme (`#0a2a5e`), background `#061a3a`, standalone display, start/scope `/`. Description mein saaf: India access blocked jab tak permission + broker likhit manzoori na mile. |
| `service-worker.js` | Sirf static shell cache: `/`, `/index.html`, `/offline.html`, `/manifest.webmanifest`, do icon. |
| `offline.html` | Deep blue/gold offline page, "Try Again" button, koi bahar ka link nahi, koi vaada nahi. |
| `icons/icon-192.png` | 192×192 icon (deep blue, gold ring/bars, "K"). |
| `icons/icon-512.png` | 512×512 icon. |
| `icons/icon-maskable-512.png` | 512×512 maskable icon (safe padding ke saath). |
| `pwa-register.html` | Website mein jodne ka chhota snippet (manifest link + service worker register). |

## Cache niyam (sakht)
- **Kabhi cache nahi:** `/login`, `/register`, `/dashboard`, `/admin`, `/panel`,
  `/payment`, `/payments`, `/checkout`, `/api/`, `/market`, `/market-data`,
  `/prices`, `/account`, `/subscription`, `/orders`, `/support/tickets`.
  Yeh raaste hamesha network se aate hain.
- Sirf same-origin **GET** par service worker kaam karta hai; POST aadi seedha network.
- Page navigation par pehle network; internet band ho to offline page.
- Static shell cache-first hai, peeche network se taaza hota hai.
- Naya version aane par purana cache saaf ho jata hai (`kabir-one-bot-shell-v1`).

## Jaanch (asal chalayi)
- Naye test: `tests/test_pwa_files.py` — **20 PASS / 0 FAIL**
  (manifest sahi JSON + naam + theme + icons, shell list mein koi private raasta nahi,
  never-cache list poori, offline page hai + vaada/link nahi, icon asal PNG aur sahi size).
- Poora suite: **426 chale, 425 PASS, 1 ERROR** — wohi purana loader ERROR
  (`test_subscription_backend` script-style hai; seedha chalane par **29 PASS / 0 FAIL**).
  Baseline 406 tha, 20 jude, koi purana test toota nahi.

## Deploy ke kadam (Kabir ki haan ke baad hi)
1. `pwa/` ki files website root par rakho (`manifest.webmanifest`, `service-worker.js`,
   `offline.html`, `icons/`).
2. Website `<head>` mein manifest link + theme-color, `</body>` se pehle register script
   (`pwa-register.html` snippet).
3. HTTPS par jaanch: install prompt, offline page, login/payment/dashboard cache **nahi**
   ho raha — teeno saboot ke saath.
4. Phone par install karke Kabir ko dikhao; uski haan par hi "taiyaar" kaho.

## Sachchai
- Abhi website par PWA **nahi** laga hai; yeh sirf taiyaar files + jaanch hai.
- Icon sada design hai; Kabir chahe to Canva se behtar icon baad mein badla ja sakta hai.
- PWA se koi LIVE trading, payment ya India access nahi khulta — saare gate pehle jaise band.

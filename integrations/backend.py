"""Kabir One Bot — Backend API khaaka (framework-free router).

Server phase mein yahi router asal HTTP server (FastAPI/Workers) ke
peeche lagega. Aaj bina server/kharcha test yogya hai: dispatch()
method+path+body lekar (status, dict) deta hai.

Endpoints:
  POST /auth/register      email+password -> customer_id (hash store)
  POST /auth/login         email+password -> session token (hash store)
  POST /auth/logout        session radd
  GET  /dashboard          session se: subscription+monitoring+pnl+history
  POST /consent            customer consent grant/revoke
  POST /subscription/activate   verified payment record se activation
  GET  /subscription/status?customer_id=
  POST /auto/toggle        Auto ON/OFF (subscription gate sahit)
  POST /auto/kill          Emergency Kill Switch
  GET  /monitoring?customer_id=
  GET  /order-log?customer_id=
  POST /signal             strategy signal -> engine (paper/demo; live band)

Niyam: India live band, approval bina live band, secret kabhi jawab
mein nahi (OrderLog redact karta hai), payment verify bina activation
nahi. Customer ka paisa Bot ke paas kabhi nahi aata.

Country gate (12 Dec 2026 Blackboard): registration / onboarding
(consent) / payment-subscription / auto / signal raaston par
country_access gate asal request par lagta hai. Product aur country
sirf server_context (server/KYC record) ya registration par save hue
server record se aate hain — body mein client ka bataya country/
product/source kabhi maanya nahi (client_claim = BLOCK). Default
product BOT hai; BOT+India har raaste par BLOCK, unknown country
BLOCK, LIVE hamesha DISABLED (broker + legal + owner approval bina).
KGF/HUB India raasta pehle jaisa ALLOW hai. Consent revoke, Auto OFF
aur Kill Switch safety ke liye hamesha khule hain.
"""
from __future__ import annotations

from typing import Optional
from urllib.parse import parse_qs, urlparse

from .auth import AuthService
from .auto_engine import AutoEngine, Signal, make_paper_engine
from .core import OrderLog
from .country_access import (BOT, ONBOARDING, PAYMENT, REGISTRATION,
                             SOURCE_SERVER_RECORD, TRADING_LIVE,
                             TRADING_PAPER, CountryAccessGate)
from .subscription import SubscriptionService, blocked_plans, public_plans

PAPER_DISCLAIMER = ("Paper Trading asal trading NAHI hai. Ismein virtual "
                    "paisa hota hai; asal labh ya nuksan nahi hota. "
                    "Live Trading anumati ke baad hi chalu hogi.")


class Backend:
    def __init__(self, country_gate: Optional[CountryAccessGate] = None,
                 default_product: str = BOT) -> None:
        self.log = OrderLog()
        self.engines: dict[str, AutoEngine] = {}
        # Default gate asal haalat hai: permitted list khali, approval 0.
        # Wahi gate SubscriptionService (teesra module) aur AuthService
        # (chautha module, RBAC + login/consent gate) ke andar bhi hai:
        # backend raasta aur seedhi service call, dono par ek hi niyam.
        self.country_gate = country_gate or CountryAccessGate()
        self.auth = AuthService(country_gate=self.country_gate)
        self.subscriptions = SubscriptionService(
            self.log, country_gate=self.country_gate)
        self.default_product = (default_product or BOT).strip().upper()
        # Registration par server record se save hua product/country.
        self.customer_access: dict[str, dict] = {}

    def _engine(self, customer_id: str) -> AutoEngine:
        if customer_id not in self.engines:
            country = self.customer_access.get(
                customer_id, {}).get("country", "IN")
            self.engines[customer_id] = make_paper_engine(customer_id, country)
        return self.engines[customer_id]

    def _gate(self, action: str, server_context: Optional[dict],
              customer_id: str = "", plan_id: str = ""):
        """Country gate faisla. Body (client) yahan kabhi nahi aata.

        Product: plan (saare plan BOT ke hain) > server_context >
        registration record > default BOT. Country/source: server_context
        > registration record > client_claim (BLOCK).
        """
        ctx = server_context or {}
        stored = self.customer_access.get(customer_id, {})
        product = (BOT if plan_id else
                   ctx.get("product") or stored.get("product")
                   or self.default_product)
        country = ctx.get("country") or stored.get("country") or ""
        source = (ctx.get("country_source") or ctx.get("source")
                  or stored.get("source") or "client_claim")
        return self.country_gate.check(
            product, action, country, source=source,
            ip_country=ctx.get("ip_country"),
            residence_country=ctx.get("residence_country"),
            billing_country=ctx.get("billing_country"))

    @staticmethod
    def _gate_block(decision):
        return 403, {"ok": False, "reason": "; ".join(decision.reasons),
                     "gate_status": decision.status,
                     "product": decision.product,
                     "country": decision.country,
                     "action": decision.action,
                     "live_status": "DISABLED"}

    def dispatch(self, method: str, path: str, body: Optional[dict] = None,
                 server_context: Optional[dict] = None):
        body = body or {}
        parsed = urlparse(path)
        route, q = parsed.path, {k: v[0] for k, v in parse_qs(parsed.query).items()}
        cid = body.get("customer_id") or q.get("customer_id", "")

        if method == "GET" and route == "/plans":
            # Public suchi mein sirf bikri yogya plan. india_paper_30d
            # bahar hai; alag blocked_plans mein BLOCK label + reason
            # ke saath dikhta hai (Bot India band, manzoori tak).
            order = ["bot_15d", "bot_1m", "bot_3m", "bot_6m", "bot_12m"]
            public = {p["plan_id"]: p for p in public_plans()}
            return 200, {"ok": True, "discount_pct": 40,
                         "paper_disclaimer": PAPER_DISCLAIMER,
                         "live_status": "DISABLED",
                         "plans": [public[pid] for pid in order
                                   if pid in public],
                         "blocked_plans": blocked_plans()}

        if method == "GET" and route == "/customer/record":
            # Har graahak ka alag record: sirf apne session se apna
            # record. Dusre ka customer_id dene se bhi nahi khulta.
            cid = self.auth.authenticate(q.get("session_token", ""))
            if cid is None:
                return 401, {"ok": False, "reason": "session sahi nahi ya khatm"}
            eng = self._engine(cid)
            return 200, {"ok": True, "customer_id": cid,
                         "mode": eng.mode, "live_status": "DISABLED",
                         "paper_disclaimer": PAPER_DISCLAIMER,
                         "subscription": self.subscriptions.status(cid),
                         "monitoring": eng.monitoring(),
                         "pnl": eng.pnl_summary(),
                         "history": eng.order_history(),
                         "logs": eng.trade_logs()}

        if method == "POST" and route == "/auth/register":
            decision = self._gate(REGISTRATION, server_context)
            if not decision.allowed:
                return self._gate_block(decision)
            # Service ke andar bhi wahi gate dobara jaanchta hai;
            # product/country/source sirf gate ke server/KYC record
            # se jata hai, body se kabhi nahi.
            ok, result = self.auth.register(
                body.get("email", ""), body.get("password", ""),
                decision.country, product=decision.product,
                country_source=decision.source or SOURCE_SERVER_RECORD,
                ip_country=(server_context or {}).get("ip_country"),
                residence_country=(server_context or {}).get(
                    "residence_country"),
                billing_country=(server_context or {}).get(
                    "billing_country"))
            if ok:
                self.customer_access[result] = {
                    "product": decision.product,
                    "country": decision.country,
                    "source": SOURCE_SERVER_RECORD}
            return (201 if ok else 400), {"ok": ok,
                                          **({"customer_id": result} if ok
                                             else {"reason": result})}

        if method == "POST" and route == "/auth/login":
            ok, result = self.auth.login(body.get("email", ""),
                                         body.get("password", ""))
            return (200 if ok else 401), {"ok": ok, **result}

        if method == "POST" and route == "/auth/logout":
            return 200, {"ok": self.auth.logout(body.get("session_token", ""))}

        if method == "GET" and route == "/dashboard":
            cid = self.auth.authenticate(q.get("session_token", ""))
            if cid is None:
                return 401, {"ok": False, "reason": "session sahi nahi ya khatm"}
            eng = self._engine(cid)
            return 200, {"ok": True, "customer_id": cid,
                         "mode": eng.mode, "live_status": "DISABLED",
                         "paper_disclaimer": PAPER_DISCLAIMER,
                         "subscription": self.subscriptions.status(cid),
                         "monitoring": eng.monitoring(),
                         "pnl": eng.pnl_summary(),
                         "history": eng.order_history()}

        if method == "POST" and route == "/consent":
            eng = self._engine(cid)
            if body.get("action") == "revoke":
                eng.revoke_consent()
                self.auth.revoke_consent(cid)
                return 200, {"ok": True, "consent": "revoked"}
            decision = self._gate(ONBOARDING, server_context, cid)
            if not decision.allowed:
                return self._gate_block(decision)
            # Auth service layer mein bhi wahi gate (chautha module):
            # registered customer ka record BOT+India/unknown/
            # client_claim ho to consent yahan bhi BLOCK hoga.
            if self.auth.has_user(cid):
                auth_decision = self.auth.grant_consent(
                    cid, body.get("terms_version", "v1"))
                if not auth_decision.allowed:
                    return 403, {"ok": False,
                                 "reason": "; ".join(auth_decision.reasons),
                                 "gate_status": auth_decision.status,
                                 "live_status": "DISABLED"}
            eng.grant_consent(body.get("terms_version", "v1"))
            return 200, {"ok": True, "consent": "granted"}

        if method == "POST" and route == "/subscription/activate":
            decision = self._gate(PAYMENT, server_context, cid,
                                  plan_id=body.get("plan_id", ""))
            if not decision.allowed:
                return self._gate_block(decision)
            # Service ke andar bhi wahi gate dobara jaanchta hai;
            # country/source sirf gate ke server/KYC record se jata
            # hai, body se kabhi nahi.
            d = self.subscriptions.activate(
                cid, body.get("plan_id", ""), body.get("payment_id", ""),
                float(body.get("amount", 0)), body.get("currency", ""),
                bool(body.get("verified")), body.get("verified_by", "manual"),
                country=decision.country,
                country_source=decision.source or SOURCE_SERVER_RECORD,
                ip_country=(server_context or {}).get("ip_country"),
                residence_country=(server_context or {}).get(
                    "residence_country"),
                billing_country=(server_context or {}).get(
                    "billing_country"))
            return (200 if d.allowed else 403), {"ok": d.allowed, "reason": "; ".join(d.reasons)}

        if method == "GET" and route == "/subscription/status":
            return 200, self.subscriptions.status(cid)

        if method == "POST" and route == "/auto/toggle":
            eng = self._engine(cid)
            if body.get("on"):
                decision = self._gate(TRADING_PAPER, server_context, cid)
                if not decision.allowed:
                    return self._gate_block(decision)
                gate = self.subscriptions.auto_gate(cid, eng.mode)
                if not gate.allowed:
                    return 403, {"ok": False, "reason": "; ".join(gate.reasons)}
            return 200, {"ok": True, **eng.set_auto(bool(body.get("on")))}

        if method == "POST" and route == "/auto/kill":
            eng = self._engine(cid)
            eng.emergency_stop(body.get("reason", "customer kill switch"))
            return 200, {"ok": True, "kill_switch": "engaged"}

        if method == "POST" and route == "/signal":
            action = (TRADING_LIVE if str(body.get("mode", "")).lower()
                      == "live" else TRADING_PAPER)
            decision = self._gate(action, server_context, cid)
            if not decision.allowed:
                return self._gate_block(decision)
            eng = self._engine(cid)
            sig = Signal(instrument=body.get("instrument", ""),
                         direction=body.get("direction", "WAIT"),
                         entry_price=float(body.get("entry_price", 0)),
                         product=body.get("product", "forex"),
                         client_order_id=str(
                             body.get("client_order_id", "") or ""))
            # Market snapshot sirf server_context se aayega (server
            # market-data seva); body mein client ka bheja snapshot /
            # verified daava kabhi maanya nahi. Snapshot na ho to
            # risk engine order BLOCK karega (stale/missing data).
            snapshot = (server_context or {}).get("market_snapshot")
            return 200, eng.on_signal(sig, market_snapshot=snapshot)

        if method == "GET" and route == "/monitoring":
            eng = self._engine(cid)
            return 200, {"monitoring": eng.monitoring(),
                         "subscription": self.subscriptions.status(cid),
                         "pnl": eng.pnl_summary()}

        if method == "GET" and route == "/order-log":
            eng = self._engine(cid)
            return 200, {"history": eng.order_history(), "logs": eng.trade_logs()}

        return 404, {"ok": False, "reason": f"route nahi mila: {method} {route}"}

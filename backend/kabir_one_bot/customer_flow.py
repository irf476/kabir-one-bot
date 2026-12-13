"""Customer-facing LIVE-READY setup flow (local prototype, 13 Dec 2026).

Flow: registration/login -> country check (India BLOCKED hard,
Kenya PENDING = waitlist) -> broker connect screen (OAuth/API
abstraction, withdrawal scope reject) -> auto-trading consent ->
dashboard (existing DashboardService reuse: Auto ON/OFF, kill
switch, positions, history, risk 7% / target 4%).

Sach saaf: ye LIVE-READY setup hai, LIVE trading nahi. Asal live
order tabhi jab desh VERIFIED + broker likhit permission + Owner
approval (LiveGate). Aaj teeno nahi hain, isliye broker connect
sirf sandbox adapter se hota hai aur customer waitlist mein rehta
hai. Koi asal paisa/order nahi. Secret yahan kabhi nahi aata —
connect sirf opaque vault reference leta hai.
"""
from __future__ import annotations

import html
import time
import uuid

from .broker import FORBIDDEN_SCOPES, SandboxAdapter, Side
from .config import CountryRegistry, CountryStatus, LiveGate
from .dashboard import DashboardService
from .engine import Signal, TradingEngine
from .store import Store, verify_password

WAITLIST_SCHEMA = """
CREATE TABLE IF NOT EXISTS waitlist (
    id TEXT PRIMARY KEY,
    customer_id TEXT NOT NULL,
    name TEXT NOT NULL,
    country TEXT NOT NULL,
    broker TEXT NOT NULL,
    consent INTEGER NOT NULL,
    status TEXT NOT NULL,      -- WAITLIST_PENDING_APPROVAL
    is_test INTEGER NOT NULL DEFAULT 0,
    created_at REAL NOT NULL
);
"""


class FlowError(ValueError):
    pass


class CustomerFlow:
    """Registration se dashboard tak ka poora customer flow."""

    def __init__(self, store: Store | None = None,
                 registry: CountryRegistry | None = None,
                 gate: LiveGate | None = None):
        self.store = store or Store()
        self.store.db.executescript(WAITLIST_SCHEMA)
        self.store.db.commit()
        self.registry = registry or CountryRegistry()
        self.gate = gate or LiveGate(registry=self.registry)
        self._engines: dict[str, TradingEngine] = {}
        self._adapters: dict[str, SandboxAdapter] = {}
        self._names: dict[str, str] = {}

    # -- 1. registration / login -------------------------------------
    def register(self, *, name: str, email: str, password: str,
                 country: str, broker: str,
                 consent: bool = False, is_test: bool = False) -> dict:
        code = (country or "").strip().upper()
        status = self.registry.status(code)
        if status is CountryStatus.BLOCKED:
            raise FlowError(
                "India BLOCKED hai — registration/onboarding band hai")
        if not name.strip() or "@" not in email or len(password) < 8:
            raise FlowError("Naam, sahi email aur 8+ akshar password chahiye")
        customer_id = f"cust-{uuid.uuid4().hex[:10]}"
        self.store.register_customer(customer_id, email, password, code)
        self._names[customer_id] = name.strip()
        waitlist_id = self._add_waitlist(customer_id, name, code, broker,
                                         consent, is_test)
        if consent:
            self.store.record_consent(customer_id, True)
        return {"customer_id": customer_id, "country": code,
                "country_status": status.value,
                "waitlist_id": waitlist_id,
                "waitlist_status": "WAITLIST_PENDING_APPROVAL",
                "live_trading": False,
                "message": ("Kenya abhi PENDING hai — aap waitlist mein "
                            "hain. Broker manzoori aate hi live connect "
                            "khulega." if code == "KE" else
                            f"{code} abhi {status.value} hai — waitlist "
                            "mein darj ho gaya.")}

    def login(self, *, email: str, password: str) -> dict:
        row = self.store.db.execute(
            "SELECT id, password_hash, country FROM customers "
            "WHERE email=?", (email,)).fetchone()
        if row is None or not verify_password(password, row[1]):
            raise FlowError("Email ya password galat hai")
        return {"customer_id": row[0], "country": row[2],
                "country_status": self.registry.status(row[2]).value}

    # -- 2. waitlist ---------------------------------------------------
    def _add_waitlist(self, customer_id, name, country, broker,
                      consent, is_test) -> str:
        wid = f"wl-{uuid.uuid4().hex[:10]}"
        self.store.db.execute(
            "INSERT INTO waitlist VALUES (?,?,?,?,?,?,?,?,?)",
            (wid, customer_id, name.strip(), country, broker.strip(),
             int(consent), "WAITLIST_PENDING_APPROVAL",
             int(is_test), time.time()))
        self.store.db.commit()
        return wid

    def waitlist(self, include_test: bool = False) -> list[dict]:
        q = ("SELECT id, customer_id, name, country, broker, consent, "
             "status, is_test FROM waitlist")
        if not include_test:
            q += " WHERE is_test=0"
        cols = ["id", "customer_id", "name", "country", "broker",
                "consent", "status", "is_test"]
        return [dict(zip(cols, r)) for r in self.store.db.execute(q)]

    # -- 3. broker connect (sandbox; live gate band) -------------------
    def connect_broker(self, customer_id: str, *, broker: str,
                       scopes: tuple = ("trade", "read"),
                       credential_ref: str = "vault:pending") -> dict:
        bad = [s for s in scopes
               if any(f in s.lower() for f in FORBIDDEN_SCOPES)]
        if bad:
            raise FlowError(
                f"Withdrawal/transfer permission band hai: {bad} — "
                "paisa customer ke apne broker account mein rahega")
        row = self.store.db.execute(
            "SELECT country FROM customers WHERE id=?",
            (customer_id,)).fetchone()
        if row is None:
            raise FlowError("Customer nahi mila — pehle registration karo")
        country = row[0]
        adapter = SandboxAdapter(balance=100_000)
        adapter.set_price("XAUUSD", 2000.0)
        session = adapter.connect(credential_ref, scopes)
        consent_row = self.store.db.execute(
            "SELECT granted FROM consents WHERE customer_id=? "
            "ORDER BY ts DESC LIMIT 1", (customer_id,)).fetchone()
        engine = TradingEngine(
            customer_id=customer_id, country=country, adapter=adapter,
            registry=self.registry,
            consent=bool(consent_row and consent_row[0]))
        self._engines[customer_id] = engine
        self._adapters[customer_id] = adapter
        ok, reasons = self.gate.check(country)
        return {"broker": broker, "mode": "sandbox",
                "session": session, "scopes": list(scopes),
                "live_gate_open": ok, "live_gate_reasons": reasons,
                "message": ("Sandbox connect ho gaya. Asal live connect "
                            "broker likhit manzoori ke baad khulega.")}

    # -- 4. consent + dashboard ---------------------------------------
    def set_consent(self, customer_id: str, granted: bool) -> dict:
        self.store.record_consent(customer_id, granted)
        engine = self._engine(customer_id)
        engine.set_consent(granted)
        return self.dashboard_state(customer_id)

    def _engine(self, customer_id: str) -> TradingEngine:
        if customer_id not in self._engines:
            raise FlowError("Pehle broker connect karo (sandbox)")
        return self._engines[customer_id]

    def dashboard(self, customer_id: str) -> DashboardService:
        return DashboardService(self._engine(customer_id), self.gate)

    def dashboard_state(self, customer_id: str) -> dict:
        state = self.dashboard(customer_id).state()
        state["name"] = self._names.get(customer_id, "")
        return state

    # -- 5. sandbox demo trade poora flow ------------------------------
    def demo_trade(self, customer_id: str) -> dict:
        """connect(sandbox) -> consent -> Auto ON -> order -> TP exit
        -> history record. Asal paisa/order bilkul nahi."""
        engine = self._engine(customer_id)
        adapter = self._adapters[customer_id]
        if not engine.consent:
            self.set_consent(customer_id, True)
        engine.set_auto(True)
        balance_before = adapter.account_balance()
        result = engine.process_signal(
            Signal("XAUUSD", Side.BUY, stop_loss=1960.0))
        self.store.record_order(customer_id, result, "XAUUSD", "BUY",
                                result.filled_quantity)
        pos = engine.snapshot()["positions"]
        tp = pos[0]["take_profit"] if pos else None
        exits = []
        if tp:
            adapter.set_price("XAUUSD", tp + 1.0)
            exits = engine.on_tick("XAUUSD", tp + 1.0)
        state = self.dashboard_state(customer_id)
        return {"order_status": result.status.value,
                "fill_price": result.fill_price,
                "quantity": result.filled_quantity,
                "stop_loss": 1960.0, "take_profit": tp,
                "exit_status": [e.status.value for e in exits],
                "balance_before": balance_before,
                "balance_after": adapter.account_balance(),
                "positions_open": len(state["positions"]),
                "history": state["history"],
                "mode": "sandbox", "live_order": False}

    # -- customer-facing flow page (ek page, saare steps) --------------
    def render_flow_html(self, customer_id: str | None = None) -> str:
        state = self.dashboard_state(customer_id) if customer_id else None
        dash = (self.dashboard(customer_id).render_html()
                if customer_id else "")
        wl = self.waitlist(include_test=True)
        wl_rows = "".join(
            f"<tr><td>{html.escape(w['name'])}</td><td>{w['country']}</td>"
            f"<td>{html.escape(w['broker'])}</td><td>{w['status']}</td>"
            f"<td>{'TEST' if w['is_test'] else ''}</td></tr>"
            for w in wl) or "<tr><td colspan=5>Waitlist khaali</td></tr>"
        name = html.escape(state["name"]) if state else ""
        return f"""<!DOCTYPE html><html lang="hi"><head><meta charset=utf-8>
<title>Kabir One Bot — Live-Ready Setup</title>
<style>body{{font-family:sans-serif;max-width:820px;margin:24px auto;
padding:0 16px;background:#0b1220;color:#e8eef7}}
.card{{background:#141e33;border:1px solid #2a3a5c;border-radius:12px;
padding:16px;margin:14px 0}}h1{{color:#f5c542}}.band{{color:#ff7b72}}
.ok{{color:#3fb950}}table{{border-collapse:collapse}}td,th{{
border:1px solid #2a3a5c;padding:6px 10px}}</style></head><body>
<h1>Kabir One Bot — Live-Ready Setup</h1>
<p><b>Sach saaf:</b> setup ready hai, <span class="band">live trading
abhi band hai</span> — broker ki likhit manzoori aate hi switch on
hoga. India BLOCKED hai. Kenya pehla desh (PENDING).</p>
<div class="card"><h2>Step 1 — Registration / Login</h2>
<p>Naam, email, password, desh. India se registration band hai.</p></div>
<div class="card"><h2>Step 2 — Desh jaanch</h2>
<p>Kenya: <b>PENDING</b> — customer waitlist mein jata hai.
Baaki desh: OFF. VERIFIED desh aaj: 0.</p></div>
<div class="card"><h2>Step 3 — Broker Connect</h2>
<p>Customer apna broker account jodega (OAuth/API). Paisa uske apne
broker account mein rahega. <b>Withdrawal permission kabhi nahi</b>
— aisi permission aate hi system rok deta hai.</p></div>
<div class="card"><h2>Step 4 — Auto-Trading Consent</h2>
<p>Customer ki saaf haan bina Auto ON nahi hota. Customer kabhi bhi
rok sakta hai.</p></div>
<div class="card"><h2>Step 5 — Dashboard</h2>
<p>Auto ON/OFF, Emergency Kill Switch, positions, history,
Risk setting 7% / Profit target 4% (target hai, guarantee nahi).</p>
{f"<p>Customer: {name}</p>" if name else ""}</div>
<div class="card"><h2>Waitlist</h2><table><tr><th>Naam</th><th>Desh</th>
<th>Broker</th><th>Sthiti</th><th></th></tr>{wl_rows}</table></div>
{dash}
</body></html>"""

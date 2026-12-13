"""Customer + Admin dashboard — working local prototype (stdlib only).

Customer: Auto ON/OFF, consent, kill switch, positions, history,
risk settings dekhna. Admin/Owner: risk settings badalna (7%/4%
config), country status, live gate sthiti. Live yahan se ON karne
ka koi button nahi hai — woh LiveGate + likhit anumati se hi hoga.
"""
from __future__ import annotations

import html
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from .config import LiveGate
from .engine import TradingEngine


class DashboardService:
    def __init__(self, engine: TradingEngine, gate: LiveGate):
        self.engine = engine
        self.gate = gate

    def state(self) -> dict:
        snap = self.engine.snapshot()
        ok, reasons = self.gate.check(self.engine.country)
        snap["live_gate"] = {"open": ok, "reasons": reasons}
        return snap

    def customer_action(self, action: str) -> dict:
        if action == "auto_on":
            self.engine.set_auto(True)
        elif action == "auto_off" or action == "stop":
            self.engine.customer_stop()
        elif action == "kill":
            self.engine.engage_kill_switch()
        elif action == "consent_on":
            self.engine.set_consent(True)
        elif action == "consent_off":
            self.engine.set_consent(False)
        else:
            raise ValueError(f"Unknown action: {action}")
        return self.state()

    def admin_update_risk(self, **kw) -> dict:
        self.engine.risk.update_config(**kw)
        return self.state()

    def render_html(self) -> str:
        s = self.state()
        rc = s["risk_config"]
        rows = "".join(
            f"<tr><td>{html.escape(p['symbol'])}</td><td>{p['side']}</td>"
            f"<td>{p['quantity']:.6f}</td><td>{p['entry']}</td>"
            f"<td>{p['stop_loss']}</td><td>{p['take_profit']}</td></tr>"
            for p in s["positions"]) or "<tr><td colspan=6>Koi position nahi</td></tr>"
        gate = "KHULA" if s["live_gate"]["open"] else \
            "BAND — " + "; ".join(s["live_gate"]["reasons"])
        return f"""<!DOCTYPE html><html><head><meta charset=utf-8>
<title>Kabir One Bot Dashboard</title></head><body>
<h1>Kabir One Bot — Dashboard ({s['mode']})</h1>
<p>Customer: {html.escape(s['customer_id'])} | Country: {s['country']}
({s['country_status']}) | Balance: {s['balance']:.2f}</p>
<p>Auto: {'ON' if s['auto_on'] else 'OFF'} | Consent:
{'haan' if s['consent'] else 'nahi'} | Kill switch:
{'ON' if s['kill_switch'] else 'OFF'}</p>
<p><b>Live gate: {html.escape(gate)}</b></p>
<p>Risk setting: {rc['risk_pct']}% | Profit target: {rc['profit_target_pct']}%
(target hai, guarantee nahi) | Max exposure: {rc['max_exposure_pct']}% |
Daily loss band: {rc['max_daily_loss_pct']}%</p>
<h2>Positions</h2><table border=1><tr><th>Symbol</th><th>Side</th>
<th>Qty</th><th>Entry</th><th>SL</th><th>TP</th></tr>{rows}</table>
<h2>History</h2><pre>{html.escape(json.dumps(s['history'], indent=1))}</pre>
<h2>Logs</h2><pre>{html.escape(json.dumps(s['events'], indent=1))}</pre>
</body></html>"""


def serve(service: DashboardService, port: int = 8765) -> HTTPServer:
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path == "/api/state":
                body = json.dumps(service.state()).encode()
                ctype = "application/json"
            else:
                body = service.render_html().encode()
                ctype = "text/html; charset=utf-8"
            self.send_response(200)
            self.send_header("Content-Type", ctype)
            self.end_headers()
            self.wfile.write(body)

        def do_POST(self):
            length = int(self.headers.get("Content-Length", 0))
            payload = json.loads(self.rfile.read(length) or b"{}")
            try:
                if self.path == "/api/action":
                    out = service.customer_action(payload["action"])
                elif self.path == "/api/admin/risk":
                    out = service.admin_update_risk(**payload)
                else:
                    self.send_response(404); self.end_headers(); return
                body = json.dumps(out).encode()
                self.send_response(200)
            except Exception as exc:  # saaf galti, secret kabhi nahi
                body = json.dumps({"error": str(exc)}).encode()
                self.send_response(400)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass

    return HTTPServer(("127.0.0.1", port), Handler)

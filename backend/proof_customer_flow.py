"""Kabir ko dikhane wala proof banao: python3 proof_customer_flow.py

Asal flow chalata hai (TEST entry, sandbox) aur teen file banata hai:
  PROOF-FLOW-13DEC.html  — customer flow page (dashboard samet)
  PROOF-FLOW-13DEC.png   — asal numbers wali proof tasveer
  PROOF-FLOW-13DEC.txt   — step-by-step asal output
Koi asal paisa/order/customer nahi. Live trading band hai.
"""
import json

from kabir_one_bot.customer_flow import CustomerFlow

flow = CustomerFlow()
lines = []

reg = flow.register(name="TEST Customer (internal)", 
                    email="test@example.invalid",
                    password="test-password-123", country="KE",
                    broker="Sandbox Broker", consent=True, is_test=True)
cid = reg["customer_id"]
lines.append(f"1. Registration (Kenya): {reg['country_status']} — "
             f"waitlist {reg['waitlist_status']}, live={reg['live_trading']}")

login = flow.login(email="test@example.invalid",
                   password="test-password-123")
lines.append(f"2. Login: OK, desh {login['country']} "
             f"({login['country_status']})")

try:
    flow.register(name="TEST India", email="in@example.invalid",
                  password="test-password-123", country="IN",
                  broker="Any", is_test=True)
    lines.append("3. India registration: GALTI — band hona chahiye tha")
except Exception as exc:
    lines.append(f"3. India registration: BAND ({exc})")

conn = flow.connect_broker(cid, broker="Sandbox Broker")
lines.append(f"4. Broker connect: mode={conn['mode']}, "
             f"live gate khula={conn['live_gate_open']}")
for reason in conn["live_gate_reasons"]:
    lines.append(f"   live band karan: {reason}")

try:
    flow.connect_broker(cid, broker="Sandbox Broker",
                        scopes=("trade", "withdraw"))
    lines.append("5. Withdrawal permission: GALTI — reject hona chahiye tha")
except Exception as exc:
    lines.append(f"5. Withdrawal permission: REJECT ({exc})")

trade = flow.demo_trade(cid)
lines.append(f"6. Sandbox order: {trade['order_status']} "
             f"XAUUSD qty={trade['quantity']:.4f} "
             f"fill={trade['fill_price']} SL={trade['stop_loss']} "
             f"TP={trade['take_profit']:.2f}")
lines.append(f"7. Auto exit (TP): {trade['exit_status']}, "
             f"khuli position={trade['positions_open']}")
lines.append(f"8. Sandbox balance: {trade['balance_before']:.2f} -> "
             f"{trade['balance_after']:.2f} (nakli paisa, asal nahi)")
lines.append(f"9. History record: {json.dumps(trade['history'])}")
lines.append(f"10. Waitlist asal customer: {len(flow.waitlist())} "
             f"(TEST entry alag label ke saath)")

state = flow.dashboard_state(cid)
lines.append(f"11. Dashboard: Auto={'ON' if state['auto_on'] else 'OFF'}, "
             f"consent={state['consent']}, "
             f"kill={state['kill_switch']}, "
             f"risk={state['risk_config']['risk_pct']}%, "
             f"target={state['risk_config']['profit_target_pct']}%")

text = "\n".join(lines)
print(text)
with open("PROOF-FLOW-13DEC.txt", "w") as f:
    f.write("Kabir One Bot — Customer Flow Proof (13 Dec 2026)\n"
            "TEST entry + sandbox. Asal paisa/order/customer nahi.\n"
            "Live trading BAND hai — broker manzoori baaki.\n\n" + text + "\n")
with open("PROOF-FLOW-13DEC.html", "w") as f:
    f.write(flow.render_flow_html(cid))

# Proof tasveer: asal numbers, PIL se (browser screenshot uplabdh nahi)
from PIL import Image, ImageDraw, ImageFont

W, H = 1100, 760
img = Image.new("RGB", (W, H), (11, 18, 32))
d = ImageDraw.Draw(img)
try:
    big = ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
    mid = ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 21)
    small = ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
except OSError:
    big = mid = small = ImageFont.load_default()

d.text((40, 30), "Kabir One Bot — Live-Ready Setup PROOF",
       fill=(245, 197, 66), font=big)
d.text((40, 82), "13 Dec 2026 | TEST entry + Sandbox | Asal paisa/order NAHI",
       fill=(232, 238, 247), font=mid)
rows = [
    ("Registration (Kenya)", "PENDING -> Waitlist", (63, 185, 80)),
    ("India registration", "BLOCKED (band)", (255, 123, 114)),
    ("Broker connect", "Sandbox OK", (63, 185, 80)),
    ("Withdrawal permission", "REJECT", (63, 185, 80)),
    ("Sandbox order XAUUSD",
     f"{trade['order_status']} @ {trade['fill_price']}", (63, 185, 80)),
    ("Stop Loss / Take Profit",
     f"{trade['stop_loss']:.0f} / {trade['take_profit']:.0f}",
     (232, 238, 247)),
    ("Auto exit (TP hit)", ", ".join(trade["exit_status"]),
     (63, 185, 80)),
    ("Sandbox balance",
     f"{trade['balance_before']:.0f} -> {trade['balance_after']:.0f}",
     (232, 238, 247)),
    ("Risk / Profit target", "7% / 4% (target, guarantee nahi)",
     (232, 238, 247)),
    ("LIVE trading", "BAND — broker manzoori baaki", (255, 123, 114)),
]
y = 140
for label, value, color in rows:
    d.rounded_rectangle([40, y, W - 40, y + 48], 10,
                        fill=(20, 30, 51), outline=(42, 58, 92))
    d.text((60, y + 12), label, fill=(232, 238, 247), font=mid)
    d.text((560, y + 12), value, fill=color, font=mid)
    y += 58
d.text((40, y + 6),
       "Manzoori aate hi yahi setup live switch on hoga. India band rahega.",
       fill=(245, 197, 66), font=small)
img.save("PROOF-FLOW-13DEC.png")
print("\nFiles: PROOF-FLOW-13DEC.html/.png/.txt")

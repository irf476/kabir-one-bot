"""
Kabir One Bot — Risk Engine (14va module, 12 Dec 2026)

Review khaamiyon ka sudhaar: order se pehle ka poora faisla ek jagah,
fail-closed. Ye module core.RiskGuard / OrderPipeline ke upar ki
parath hai — AutoEngine isi se jaanch karata hai, aur pipeline ke
andar bhi wahi jaanch dobara hoti hai (defense in depth).

Pakke niyam:
  * per-trade risk 4%, objective 7% (parameter, guarantee nahi),
    capital use 15% ya 25%, kul exposure cap 25%;
  * stop-loss + objective lazmi, sahi disha mein, ghoshit rakam
    asal SL/objective rakam se kam dikhana BLOCK;
  * daily-loss seema (8%) chhoote hi din bhar band;
  * Auto OFF ya consent radd/missing -> naya order BLOCK;
  * duplicate client_order_id -> BLOCK, adapter tak baat nahi;
  * stale / future / unverified / galat-contract market snapshot
    -> BLOCK; snapshot bina order BLOCK;
  * lot size ka gunaank na ho ya tick par keemat na baithe -> BLOCK;
  * kill switch: naye order band + khuli position band karne ki
    koshish adapter se, aur band hona VERIFY hue bina position
    band nahi maani jayegi;
  * LIVE har raaste par DISABLED — ye module live order ka koi
    raasta deta hi nahi, paper/mock/demo hi chalega.

No network, no secret, no asal order. Standard library only.
"""

from __future__ import annotations

import math
import time
from typing import Any, Optional

try:
    from .core import (ALLOW, BLOCK, DISABLED, AccountState, Decision,
                       OrderIntent, RiskGuard)
    from .market_data import check_market_snapshot
except ImportError:  # pragma: no cover
    from core import (ALLOW, BLOCK, DISABLED, AccountState, Decision,
                      OrderIntent, RiskGuard)
    from market_data import check_market_snapshot

RISK_PCT = 4.0
OBJECTIVE_PCT = 7.0
CAPITAL_CHOICES_PCT = (15.0, 25.0)
MAX_EXPOSURE_PCT = 25.0
MAX_DAILY_LOSS_PCT = 8.0

# Adapter ke band-karne ke jawab mein ye status hi "band hua" maane
# jayenge, woh bhi sahi order_id + verified=True ke saath.
VERIFIED_CLOSE_STATUSES = ("CLOSED", "CLOSED_PAPER", "CLOSED_DEMO",
                           "FILLED_CLOSE", "POSITION_CLOSED")


class RiskEngine:
    """Ek customer/mode ke liye risk faisla + duplicate yaad."""

    def __init__(self, capital_choice_pct: float = 15.0,
                 max_daily_loss_pct: float = MAX_DAILY_LOSS_PCT,
                 max_trades_per_day: int = 4,
                 max_snapshot_age_seconds: float = 15.0) -> None:
        self.guard = RiskGuard(risk_per_trade_pct=RISK_PCT,
                               objective_pct=OBJECTIVE_PCT,
                               capital_choice_pct=capital_choice_pct,
                               max_exposure_pct=MAX_EXPOSURE_PCT,
                               max_daily_loss_pct=max_daily_loss_pct,
                               max_trades_per_day=max_trades_per_day)
        self.max_snapshot_age_seconds = max_snapshot_age_seconds
        self._seen: set = set()

    def evaluate(self, intent: OrderIntent, account: AccountState, *,
                 auto_on: bool,
                 consent_decision: Decision,
                 kill_decision: Decision,
                 market_snapshot: Any = None,
                 now: Optional[float] = None) -> Decision:
        """Poora pre-order faisla. Koi bhi jaanch fail = BLOCK/DISABLED.

        Duplicate id yahin darj hoti hai: ek id ek hi baar jaanch
        se guzregi, dusri baar seedha BLOCK.
        """
        decision = intent.validate().merge(account.validate())

        if intent.mode == "live":
            decision = decision.merge(Decision(DISABLED, [
                "LIVE DISABLED hai: risk engine live order ka raasta "
                "deta hi nahi"]))
        if not auto_on:
            decision = decision.merge(Decision(BLOCK, [
                "Auto Trading OFF hai: naya order BLOCK"]))
        decision = decision.merge(consent_decision)
        decision = decision.merge(kill_decision)

        cid = str(intent.client_order_id or "").strip()
        if not cid:
            decision = decision.merge(Decision(BLOCK, [
                "client_order_id missing hai: duplicate rok bina "
                "order BLOCK"]))
        else:
            key = (intent.customer_id, intent.broker, intent.mode, cid)
            if key in self._seen:
                decision = decision.merge(Decision(BLOCK, [
                    "duplicate client_order_id %r: order dobara nahi "
                    "bheja jayega" % cid]))
            else:
                self._seen.add(key)

        decision = decision.merge(check_market_snapshot(
            market_snapshot, intent.instrument, now=now,
            max_age_seconds=self.max_snapshot_age_seconds,
            expected_contract_id=intent.contract_id,
            quantity=intent.quantity,
            prices=(intent.entry_price, intent.stop_loss_price,
                    intent.objective_price)))
        if market_snapshot is not None and intent.entry_price is not None:
            price = getattr(market_snapshot, "price", None)
            if isinstance(price, (int, float)) and math.isfinite(price) \
                    and price > 0:
                drift = abs(price - intent.entry_price) / price
                if drift > 0.02:
                    decision = decision.merge(Decision(BLOCK, [
                        "snapshot keemat %.6g aur entry keemat %.6g mein "
                        "2%% se zyada antar: BLOCK"
                        % (price, intent.entry_price)]))

        if decision.allowed:
            decision = decision.merge(self.guard.check(intent, account))
        return decision


def verify_close_result(result: Any, order_id: str) -> tuple:
    """Adapter ka close jawab asal mein band hone ka saboot hai?

    Return (verified: bool, wajah: str). Sirf status shabd kaafi
    nahi: sahi order_id + verified=True lazmi hai. Kuch bhi kam ho
    to position khuli hi maani jayegi (fail closed).
    """
    if not isinstance(result, dict):
        return False, "adapter close jawab dict nahi hai"
    status = str(result.get("status", "")).upper()
    if status not in VERIFIED_CLOSE_STATUSES:
        return False, "close status %r verified suchi mein nahi" % status
    if str(result.get("order_id", "")) != str(order_id):
        return False, "close jawab ka order_id mel nahi khata"
    if result.get("verified") is not True:
        return False, "close jawab mein verified=True nahi hai"
    return True, "close verified (%s)" % status


def close_position_verified(adapter: Any, order_id: str,
                            exit_price: float) -> dict:
    """Adapter se position band karao aur saboot jaancho.

    Adapter ke paas close_position hi na ho, error aaye, ya jawab
    verify na ho — teeno haalat mein verified=False aur wajah saaf.
    Ye function khud position band nahi maanta; faisla caller ka hai.
    """
    closer = getattr(adapter, "close_position", None)
    if closer is None:
        return {"order_id": order_id, "verified": False,
                "status": "CLOSE_UNVERIFIED",
                "reason": "adapter ke paas close_position raasta nahi hai"}
    try:
        result = closer(order_id, exit_price)
    except Exception as exc:  # adapter error = band nahi hua
        return {"order_id": order_id, "verified": False,
                "status": "CLOSE_UNVERIFIED",
                "reason": "adapter close error: %s" % exc}
    verified, why = verify_close_result(result, order_id)
    return {"order_id": order_id, "verified": verified,
            "status": "CLOSE_VERIFIED" if verified else "CLOSE_UNVERIFIED",
            "reason": why, "adapter_result": result,
            "checked_at": time.time()}

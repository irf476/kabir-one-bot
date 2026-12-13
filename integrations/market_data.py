"""
Market data — asal public API + Dhan feed design (12 Dec 2026).

CoinDCX public ticker bina key ke asal chalta hai:
  GET https://api.coindcx.com/exchange/ticker
  GET https://api.coindcx.com/exchange/v1/markets_details
Dhan scrip master public hai:
  GET https://images.dhan.co/api-data/api-scrip-master-detailed.csv
Dhan live price (POST /v2/marketfeed/ltp|ohlc|quote, wss://api-feed.dhan.co)
ke liye access-token + Data API plan chahiye — kharcha manzoori bina
nahi lagega, isliye yahan sirf payload design hai, asal call token
milne par connection.validate ke baad hogi.
"""
from __future__ import annotations
import csv, datetime, io, json, urllib.request, urllib.error

IST = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
COINDCX_TICKER = "https://api.coindcx.com/exchange/ticker"
COINDCX_MARKETS_DETAILS = "https://api.coindcx.com/exchange/v1/markets_details"
DHAN_SCRIP_MASTER = "https://images.dhan.co/api-data/api-scrip-master-detailed.csv"

def _get(url, timeout=60):
    req = urllib.request.Request(url, headers={"User-Agent": "KabirOneBot/1.0",
                                                "Accept": "application/json"})
    started = datetime.datetime.now(IST).isoformat()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return started, r.status, r.read(), dict(r.headers)
    except urllib.error.HTTPError as e:
        return started, e.code, e.read(), dict(e.headers)

def coindcx_tickers(markets=("BTCINR", "ETHINR", "USDTINR", "SOLINR", "XRPINR")):
    """Asal public call. Return (proof_dict, {market: row})."""
    started, status, raw, _ = _get(COINDCX_TICKER)
    rows = json.loads(raw.decode()) if status == 200 else []
    picked = {r["market"]: r for r in rows if r.get("market") in markets}
    proof = {"endpoint": "GET " + COINDCX_TICKER, "called_at_ist": started,
             "http_status": status, "response_bytes": len(raw),
             "total_markets_in_response": len(rows),
             "auth": "none (public)", "picked": picked}
    return proof, picked

def coindcx_market_rules(market="BTCINR"):
    started, status, raw, _ = _get(COINDCX_MARKETS_DETAILS)
    rows = json.loads(raw.decode()) if status == 200 else []
    row = next((r for r in rows if r.get("symbol") == market
                or r.get("pair") == market), None)
    return {"endpoint": "GET " + COINDCX_MARKETS_DETAILS,
            "called_at_ist": started, "http_status": status,
            "response_bytes": len(raw), "total_rows": len(rows),
            "market": market, "rule": row}

def dhan_scrip_master():
    started, status, raw, headers = _get(DHAN_SCRIP_MASTER)
    rows = list(csv.DictReader(io.StringIO(raw.decode("utf-8", "replace")))) \
        if status == 200 else []
    proof = {"endpoint": "GET " + DHAN_SCRIP_MASTER, "called_at_ist": started,
             "http_status": status, "response_bytes": len(raw),
             "last_modified": headers.get("Last-Modified") or headers.get("last-modified"),
             "total_rows": len(rows), "auth": "none (public)"}
    return proof, rows

def resolve_dhan_contract(rows, exch, segment, underlying, instrument,
                          today=None):
    """Nearest expiry >= today wala asal contract. Na mile to None —
    order BLOCK hoga, ID invent nahi hogi."""
    today = today or datetime.datetime.now(IST).date()
    cand = []
    for r in rows:
        if (r.get("EXCH_ID") == exch and r.get("SEGMENT") == segment
                and r.get("UNDERLYING_SYMBOL") == underlying
                and r.get("INSTRUMENT") == instrument):
            try:
                exp = datetime.date.fromisoformat(r["SM_EXPIRY_DATE"][:10])
            except Exception:
                continue
            if exp >= today:
                cand.append((exp, r))
    if not cand:
        # sabse aage ki expiry batao taaki stale master saaf dikhe
        all_exp = sorted(r["SM_EXPIRY_DATE"][:10] for r in rows
                         if r.get("EXCH_ID") == exch
                         and r.get("UNDERLYING_SYMBOL") == underlying
                         and r.get("INSTRUMENT") == instrument)
        return {"resolved": False, "underlying": underlying, "exchange": exch,
                "reason": "scrip master mein aaj ke baad expiry wala contract nahi",
                "latest_expiry_in_master": all_exp[-1] if all_exp else None,
                "contracts_in_master": len(all_exp)}
    cand.sort(key=lambda x: x[0])
    exp, r = cand[0]
    return {"resolved": True, "underlying": underlying, "exchange": exch,
            "segment": segment, "instrument": instrument,
            "security_id": r["SECURITY_ID"], "display_name": r["DISPLAY_NAME"],
            "expiry": str(exp), "lot_size_in_master": r["LOT_SIZE"],
            "tick_size_in_master": r["TICK_SIZE"],
            "freeze_qty": r.get("SM_FREEZE_QTY"),
            "next_contracts": [{"expiry": str(e), "security_id": x["SECURITY_ID"],
                                "display_name": x["DISPLAY_NAME"]}
                               for e, x in cand[1:3]]}

def dhan_marketfeed_payload(segment, security_ids):
    """POST /v2/marketfeed/ltp body shape (official). Asal call ke liye
    access-token + Data API plan chahiye."""
    return {segment: [int(s) for s in security_ids]}

# --------------------------------------------------------------------------
# Market snapshot — order se pehle freshness / contract / lot jaanch
# --------------------------------------------------------------------------
# Ye hissa koi network call nahi karta. Snapshot asal feed se aaye ya
# paper simulation se, order raaste par uski umar, source, verified
# sthiti, contract aur lot/tick jaanch lazmi hai. Stale, future-dated,
# unverified ya galat contract wala snapshot = BLOCK (fail closed).

import math as _math
import time as _time
from dataclasses import dataclass as _dataclass
from typing import Optional as _Optional

try:
    from .core import ALLOW as _ALLOW, BLOCK as _BLOCK, Decision as _Decision
except ImportError:  # pragma: no cover - seedha file chalane par
    from core import ALLOW as _ALLOW, BLOCK as _BLOCK, Decision as _Decision

DEFAULT_MAX_SNAPSHOT_AGE_SECONDS = 15.0
MAX_CLOCK_SKEW_SECONDS = 5.0


@_dataclass
class MarketSnapshot:
    """Ek instrument ki ek pal ki keemat, saboot ke saath.

    verified=True ka matlab: ye snapshot bharosemand feed/simulation
    record se aaya hai aur uski pehchan jaanchi gayi hai. Client ke
    bheje hue daave par verified kabhi set nahi hona chahiye — server
    side market-data seva hi ye bharegi.
    """
    instrument: str
    price: float
    timestamp: float                 # epoch seconds
    source: str = ""
    verified: bool = False
    contract_id: str = ""            # broker ka asal symbol/epic/security id
    lot_size: _Optional[float] = None
    tick_size: _Optional[float] = None
    expiry: _Optional[object] = None  # date/datetime ya ISO date string

    def validate(self, expected_instrument: str = "", *,
                 now: _Optional[float] = None,
                 max_age_seconds: float = DEFAULT_MAX_SNAPSHOT_AGE_SECONDS,
                 expected_contract_id: str = "",
                 quantity: _Optional[float] = None,
                 prices=()):
        """Snapshot order yogya hai ya nahi — Decision (ALLOW/BLOCK)."""
        reasons = []
        now = _time.time() if now is None else now
        if not self.instrument or not str(self.instrument).strip():
            reasons.append("market snapshot instrument missing: BLOCK")
        if expected_instrument and self.instrument != expected_instrument:
            reasons.append(
                "market snapshot instrument %r order instrument %r se "
                "mel nahi khata: BLOCK" % (self.instrument,
                                           expected_instrument))
        if not isinstance(self.price, (int, float)) or \
                not _math.isfinite(self.price) or self.price <= 0:
            reasons.append("market snapshot price sahi nahi: BLOCK")
        if not isinstance(self.timestamp, (int, float)) or \
                not _math.isfinite(self.timestamp) or self.timestamp <= 0:
            reasons.append("market snapshot timestamp sahi nahi: BLOCK")
        else:
            age = now - self.timestamp
            if age < -MAX_CLOCK_SKEW_SECONDS:
                reasons.append(
                    "market snapshot future-dated hai (%.1fs aage): BLOCK"
                    % (-age))
            elif age > max_age_seconds:
                reasons.append(
                    "market data stale hai: umar %.1fs, seema %.1fs: BLOCK"
                    % (age, max_age_seconds))
        if not str(self.source or "").strip():
            reasons.append("market snapshot source missing: BLOCK")
        if not self.verified:
            reasons.append("market snapshot verified nahi hai: BLOCK")
        if expected_contract_id:
            if not self.contract_id:
                reasons.append(
                    "contract id snapshot mein missing hai, order "
                    "contract %r jaancha nahi ja sakta: BLOCK"
                    % expected_contract_id)
            elif str(self.contract_id) != str(expected_contract_id):
                reasons.append(
                    "galat contract: snapshot %r, order %r: BLOCK"
                    % (self.contract_id, expected_contract_id))
        # Expiry: guzra hua contract kabhi order yogya nahi.
        if self.expiry is not None:
            exp_date = None
            if isinstance(self.expiry, datetime.datetime):
                exp_date = self.expiry.date()
            elif isinstance(self.expiry, datetime.date):
                exp_date = self.expiry
            elif isinstance(self.expiry, str):
                try:
                    exp_date = datetime.date.fromisoformat(
                        self.expiry[:10])
                except ValueError:
                    reasons.append("contract expiry samajh nahi aayi: BLOCK")
            else:
                reasons.append("contract expiry samajh nahi aayi: BLOCK")
            if exp_date is not None:
                today = datetime.datetime.fromtimestamp(
                    now, datetime.timezone.utc).date()
                if exp_date < today:
                    reasons.append(
                        "contract expiry %s guzar chuki hai: BLOCK"
                        % exp_date.isoformat())
        # Lot / tick jaanch.
        for label, value in (("lot_size", self.lot_size),
                             ("tick_size", self.tick_size)):
            if value is not None and (not isinstance(value, (int, float))
                                      or not _math.isfinite(value)
                                      or value <= 0):
                reasons.append("%s sahi nahi hai: BLOCK" % label)
        if quantity is not None:
            if not isinstance(quantity, (int, float)) or \
                    not _math.isfinite(quantity) or quantity <= 0:
                reasons.append("quantity sahi nahi hai: BLOCK")
            elif self.lot_size:
                lots = quantity / self.lot_size
                if abs(lots - round(lots)) > 1e-6 or round(lots) < 1:
                    reasons.append(
                        "quantity %r lot size %r ka gunaank nahi hai: BLOCK"
                        % (quantity, self.lot_size))
        if self.tick_size:
            for p in prices:
                if p is None:
                    continue
                ticks = p / self.tick_size
                if abs(ticks - round(ticks)) > 1e-6:
                    reasons.append(
                        "price %r tick size %r par nahi baithta: BLOCK"
                        % (p, self.tick_size))
                    break
        if reasons:
            return _Decision(_BLOCK, reasons)
        return _Decision(_ALLOW, [
            "market snapshot fresh (umar %.1fs), verified, source %s"
            % (max(0.0, now - self.timestamp), self.source)])


def check_market_snapshot(snapshot, expected_instrument: str = "", **kw):
    """Snapshot None ho to bhi BLOCK — bina keemat saboot order nahi."""
    if snapshot is None:
        return _Decision(_BLOCK, [
            "market snapshot missing hai: bina fresh verified keemat "
            "order BLOCK"])
    return snapshot.validate(expected_instrument, **kw)

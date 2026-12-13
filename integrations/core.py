"""
Kabir One Bot — Broker Integration Core (DEMO / SANDBOX ONLY)

Live order is DISABLED in code. This module is the safety layer that must
sit in front of every broker/exchange adapter:

  GeoBlock -> ConsentGate -> KillSwitch -> RiskGuard -> Adapter -> OrderLog

Rules locked here (12 Dec 2026 report + Kabir discipline spec):
  * No explicit customer consent  -> no order.
  * Risk per trade max 4% of balance; capital use choice 15% or 25%;
    total exposure hard cap 25%; max daily loss -> auto stop;
    no stop-loss -> no order. Limit breach -> BLOCK / WAIT.
  * Kill switch: one action stops all new orders.
  * Restricted countries/regions always blocked; India forex/CFD live
    blocked (paper only); every country is Disabled for LIVE by default
    until written approval is recorded in `approved_live_countries`.
  * API keys: withdrawal permission must be OFF; password / OTP /
    private key / seed phrase are never accepted for storage.

No network call, no account, no key is needed to import or test this file.
Standard library only.
"""

from __future__ import annotations

import hashlib
import math
import hmac
import json
import os
import secrets
import time
from dataclasses import dataclass, field, asdict
from typing import Any, Callable, Optional

# --------------------------------------------------------------------------
# Shared types
# --------------------------------------------------------------------------

ALLOW = "ALLOW"
BLOCK = "BLOCK"
WAIT = "WAIT"
DISABLED = "DISABLED"


@dataclass
class Decision:
    status: str  # ALLOW / BLOCK / WAIT / DISABLED
    reasons: list = field(default_factory=list)

    @property
    def allowed(self) -> bool:
        return self.status == ALLOW

    def merge(self, other: "Decision") -> "Decision":
        """Combine two decisions; the stricter one wins."""
        order = {ALLOW: 0, WAIT: 1, BLOCK: 2, DISABLED: 3}
        status = self.status if order[self.status] >= order[other.status] else other.status
        return Decision(status=status, reasons=self.reasons + other.reasons)


@dataclass
class OrderIntent:
    """What the strategy/customer wants. Direction uses neutral language:
    'UP' (long) / 'DOWN' (short). Adapters map it to each API's own words."""
    customer_id: str
    broker: str                 # e.g. 'oanda', 'ig', 'binance'
    instrument: str             # e.g. 'EUR_USD', 'CS.D.EURUSD.MINI.IP', 'BTCUSDT'
    direction: str              # 'UP' or 'DOWN'
    quantity: float             # units / size / base quantity (adapter-specific)
    notional: float             # order value in account currency
    risk_amount: float          # money lost if stop-loss hits, account currency
    stop_loss_price: Optional[float] = None
    objective_price: Optional[float] = None
    product: str = "forex"      # 'forex' | 'cfd' | 'crypto_spot' | 'equity' ...
    mode: str = "demo"          # 'demo' | 'paper' | 'testnet' | 'live'
    country: str = ""           # ISO-3166 alpha-2 of the customer, e.g. 'IN'
    entry_price: Optional[float] = None   # sizing ke samay ki keemat
    objective_amount: Optional[float] = None  # objective hit par rakam
    client_order_id: str = ""   # duplicate rok ke liye lazmi pehchan
    contract_id: str = ""       # broker ka asal contract/symbol id
    lot_size: Optional[float] = None
    tick_size: Optional[float] = None

    def validate(self) -> Decision:
        reasons = []
        if self.direction not in ("UP", "DOWN"):
            reasons.append("direction must be UP or DOWN")
        # NaN/inf tulna ko hamesha jhootha bana kar seema paar kara
        # sakte hain — isiliye har number finite hona lazmi hai.
        for label, value in (("quantity", self.quantity),
                             ("notional", self.notional),
                             ("risk_amount", self.risk_amount),
                             ("entry_price", self.entry_price),
                             ("stop_loss_price", self.stop_loss_price),
                             ("objective_price", self.objective_price),
                             ("objective_amount", self.objective_amount),
                             ("lot_size", self.lot_size),
                             ("tick_size", self.tick_size)):
            if value is not None and (not isinstance(value, (int, float))
                                      or not math.isfinite(value)):
                reasons.append("%s finite number hona chahiye" % label)
        if isinstance(self.quantity, (int, float)) and self.quantity <= 0:
            reasons.append("quantity must be > 0")
        if isinstance(self.notional, (int, float)) and self.notional <= 0:
            reasons.append("notional must be > 0")
        if isinstance(self.risk_amount, (int, float)) and self.risk_amount < 0:
            reasons.append("risk_amount cannot be negative")
        if self.entry_price is not None and self.entry_price <= 0:
            reasons.append("entry_price must be > 0")
        if self.lot_size is not None and self.lot_size <= 0:
            reasons.append("lot_size must be > 0")
        if self.tick_size is not None and self.tick_size <= 0:
            reasons.append("tick_size must be > 0")
        if self.mode not in ("demo", "paper", "testnet", "live"):
            reasons.append("unknown mode: %s" % self.mode)
        if not str(self.customer_id or "").strip():
            reasons.append("customer_id missing")
        if not str(self.instrument or "").strip():
            reasons.append("instrument missing")
        return Decision(BLOCK if reasons else ALLOW, reasons)


@dataclass
class AccountState:
    balance: float
    open_exposure: float = 0.0      # total open notional, account currency
    day_pnl: float = 0.0            # realised + unrealised today (negative = loss)
    trades_today: int = 0

    def validate(self) -> Decision:
        reasons = []
        for label, value in (("balance", self.balance),
                             ("open_exposure", self.open_exposure),
                             ("day_pnl", self.day_pnl)):
            if not isinstance(value, (int, float)) or not math.isfinite(value):
                reasons.append("account %s finite number hona chahiye" % label)
        if isinstance(self.open_exposure, (int, float)) and \
                self.open_exposure < 0:
            reasons.append("open_exposure negative nahi ho sakta")
        if not isinstance(self.trades_today, int) or self.trades_today < 0:
            reasons.append("trades_today sahi ginati honi chahiye")
        return Decision(BLOCK if reasons else ALLOW, reasons)


# --------------------------------------------------------------------------
# 1. ConsentGate — customer ki spasht anumati bina order band
# --------------------------------------------------------------------------

@dataclass
class ConsentRecord:
    customer_id: str
    broker: str
    mode: str                   # consent is per broker AND per mode
    terms_version: str
    granted_at: float
    expires_at: Optional[float] = None
    revoked_at: Optional[float] = None


class ConsentGate:
    """Explicit, recorded, revocable customer consent.

    Default state: NO consent for anyone -> every order is blocked.
    Consent for demo never implies consent for live.
    """

    def __init__(self) -> None:
        self._records: dict = {}

    def grant(self, customer_id: str, broker: str, mode: str,
              terms_version: str, ttl_seconds: Optional[float] = None) -> ConsentRecord:
        now = time.time()
        rec = ConsentRecord(
            customer_id=customer_id, broker=broker, mode=mode,
            terms_version=terms_version, granted_at=now,
            expires_at=(now + ttl_seconds) if ttl_seconds else None,
        )
        self._records[(customer_id, broker, mode)] = rec
        return rec

    def revoke(self, customer_id: str, broker: str, mode: str) -> None:
        rec = self._records.get((customer_id, broker, mode))
        if rec:
            rec.revoked_at = time.time()

    def check(self, customer_id: str, broker: str, mode: str) -> Decision:
        rec = self._records.get((customer_id, broker, mode))
        if rec is None:
            return Decision(BLOCK, ["no explicit consent recorded for %s/%s/%s"
                                    % (customer_id, broker, mode)])
        if rec.revoked_at is not None:
            return Decision(BLOCK, ["consent revoked by customer"])
        if rec.expires_at is not None and time.time() > rec.expires_at:
            return Decision(BLOCK, ["consent expired, fresh consent required"])
        return Decision(ALLOW, ["consent on record (terms %s)" % rec.terms_version])


# --------------------------------------------------------------------------
# 2. RiskGuard — 4% per-trade, 15/25% capital, 25% cap, daily loss
# --------------------------------------------------------------------------

class RiskGuard:
    """Kabir discipline limits. Breach -> BLOCK (hard) or WAIT (soft).

    Pakke niyam (14va module, 12 Dec 2026):
      * per-trade risk capital ka 4% se zyada kabhi nahi — ghoshit
        risk_amount hi nahi, entry/SL doori se nikla asal risk bhi;
      * objective capital ka 7% se zyada kabhi nahi (parameter hai,
        guaranteed profit nahi);
      * capital use choice 15% ya 25%, kul exposure cap 25%;
      * stop-loss aur objective dono lazmi, dono sahi disha mein;
      * daily-loss seema chhoote hi din ke liye band;
      * NaN/inf/galat number = BLOCK (fail closed).
    """

    def __init__(self,
                 risk_per_trade_pct: float = 4.0,
                 objective_pct: float = 7.0,
                 capital_choice_pct: float = 15.0,
                 max_exposure_pct: float = 25.0,
                 max_daily_loss_pct: float = 8.0,
                 max_trades_per_day: int = 4) -> None:
        for label, value in (("risk_per_trade_pct", risk_per_trade_pct),
                             ("objective_pct", objective_pct),
                             ("capital_choice_pct", capital_choice_pct),
                             ("max_exposure_pct", max_exposure_pct),
                             ("max_daily_loss_pct", max_daily_loss_pct)):
            if not isinstance(value, (int, float)) or not math.isfinite(value) \
                    or value <= 0:
                raise ValueError("%s sahi positive number ho" % label)
        if capital_choice_pct not in (15.0, 25.0):
            raise ValueError("capital choice must be 15 or 25 (percent)")
        if risk_per_trade_pct > 4.0:
            raise ValueError("risk per trade cannot exceed 4%")
        if objective_pct > 7.0:
            raise ValueError("objective cannot exceed 7%")
        if max_exposure_pct > 25.0:
            raise ValueError("total exposure cap cannot exceed 25%")
        if capital_choice_pct > max_exposure_pct:
            raise ValueError("capital choice exposure cap se zyada nahi")
        if max_daily_loss_pct > 8.0:
            raise ValueError("max daily loss 8% se zyada nahi rakha ja sakta")
        if max_trades_per_day not in (4, 8):
            raise ValueError("max trades per day choice is 4 or 8")
        self.risk_per_trade_pct = float(risk_per_trade_pct)
        self.objective_pct = float(objective_pct)
        self.capital_choice_pct = float(capital_choice_pct)
        self.max_exposure_pct = float(max_exposure_pct)
        self.max_daily_loss_pct = float(max_daily_loss_pct)
        self.max_trades_per_day = max_trades_per_day

    def check(self, intent: OrderIntent, account: AccountState) -> Decision:
        reasons: list = []
        status = ALLOW

        def block(msg):
            nonlocal status
            status = BLOCK
            reasons.append(msg)

        valid = intent.validate().merge(account.validate())
        if not valid.allowed:
            return Decision(BLOCK, valid.reasons)
        bal = account.balance
        if bal <= 0:
            return Decision(BLOCK, ["balance is zero or negative"])

        # Bina stop-loss / objective order nahi.
        if intent.stop_loss_price is None:
            block("stop-loss missing: order without stop-loss is blocked")
        if intent.objective_price is None:
            block("objective missing: order without objective is blocked")

        # Entry keemat ho to disha + asal rakam dono jaancho. Ghoshit
        # risk/objective asal se kam dikhaya gaya ho to bhi BLOCK —
        # kagaz par chhota risk dikha kar seema paar nahi hogi.
        tol = 1e-6
        if intent.entry_price is not None:
            entry = intent.entry_price
            if intent.stop_loss_price is not None:
                sl = intent.stop_loss_price
                if (intent.direction == "UP" and sl >= entry) or \
                        (intent.direction == "DOWN" and sl <= entry):
                    block("stop-loss galat disha mein hai (entry %.6g, "
                          "SL %.6g, %s)" % (entry, sl, intent.direction))
                actual_risk = intent.quantity * abs(entry - sl)
                if actual_risk > intent.risk_amount + max(tol, actual_risk * 1e-9):
                    block("ghoshit risk %.2f asal SL risk %.2f se kam hai: "
                          "BLOCK" % (intent.risk_amount, actual_risk))
                if actual_risk > bal * self.risk_per_trade_pct / 100.0 + tol:
                    block("asal SL risk %.2f 4%% per-trade seema %.2f se "
                          "zyada hai" % (actual_risk,
                                         bal * self.risk_per_trade_pct / 100.0))
            if intent.objective_price is not None:
                obj = intent.objective_price
                if (intent.direction == "UP" and obj <= entry) or \
                        (intent.direction == "DOWN" and obj >= entry):
                    block("objective galat disha mein hai (entry %.6g, "
                          "objective %.6g, %s)" % (entry, obj,
                                                   intent.direction))
                actual_obj = intent.quantity * abs(obj - entry)
                if actual_obj > bal * self.objective_pct / 100.0 + tol:
                    block("objective rakam %.2f 7%% seema %.2f se zyada hai"
                          % (actual_obj, bal * self.objective_pct / 100.0))
                if intent.objective_amount is not None and \
                        intent.objective_amount > bal * self.objective_pct / 100.0 + tol:
                    block("ghoshit objective rakam 7%% seema se zyada hai")
        elif intent.objective_amount is not None and \
                intent.objective_amount > bal * self.objective_pct / 100.0 + tol:
            block("objective rakam 7%% seema se zyada hai")

        # 4% per-trade risk (ghoshit rakam par bhi).
        max_risk = bal * self.risk_per_trade_pct / 100.0
        if intent.risk_amount > max_risk + tol:
            block("risk %.2f exceeds 4%% per-trade limit %.2f"
                  % (intent.risk_amount, max_risk))
        if intent.risk_amount <= 0:
            block("risk_amount zero hai: SL risk hisaab bina order BLOCK")

        # Capital use choice 15% / 25% per order.
        max_capital = bal * self.capital_choice_pct / 100.0
        if intent.notional > max_capital + tol:
            block("notional %.2f exceeds capital choice %g%% limit %.2f"
                  % (intent.notional, self.capital_choice_pct, max_capital))

        # 25% total exposure hard cap.
        max_exposure = bal * self.max_exposure_pct / 100.0
        if account.open_exposure + intent.notional > max_exposure + tol:
            block("total exposure %.2f would exceed 25%% cap %.2f"
                  % (account.open_exposure + intent.notional, max_exposure))

        # Lot / tick: quantity lot ka gunaank, keematein tick par.
        if intent.lot_size:
            lots = intent.quantity / intent.lot_size
            if abs(lots - round(lots)) > 1e-6 or round(lots) < 1:
                block("quantity %r lot size %r ka gunaank nahi hai"
                      % (intent.quantity, intent.lot_size))
        if intent.tick_size:
            for label, price in (("entry", intent.entry_price),
                                 ("stop-loss", intent.stop_loss_price),
                                 ("objective", intent.objective_price)):
                if price is None:
                    continue
                ticks = price / intent.tick_size
                if abs(ticks - round(ticks)) > 1e-6:
                    block("%s price %r tick size %r par nahi baithta"
                          % (label, price, intent.tick_size))

        # Maximum daily loss -> din ke liye band.
        max_loss = bal * self.max_daily_loss_pct / 100.0
        if account.day_pnl <= -max_loss:
            block("max daily loss reached (%.2f), trading stopped for today"
                  % account.day_pnl)

        # Din mein trade ginati seema.
        if account.trades_today >= self.max_trades_per_day:
            if status == ALLOW:
                status = WAIT
            reasons.append("daily trade limit %d reached: WAIT"
                           % self.max_trades_per_day)

        if status == ALLOW:
            reasons.append("risk checks passed (4%% risk / 7%% objective / "
                           "%g%% capital / 25%% cap)"
                           % self.capital_choice_pct)
        return Decision(status, reasons)


# --------------------------------------------------------------------------
# 3. KillSwitch — ek click, sab band
# --------------------------------------------------------------------------

class KillSwitch:
    """Global + per-customer emergency stop. Engaged = no new order,
    whatever consent/risk say. Release needs an explicit action."""

    def __init__(self) -> None:
        self._global: Optional[dict] = None
        self._per_customer: dict = {}

    def engage(self, reason: str, by: str, customer_id: Optional[str] = None) -> None:
        entry = {"reason": reason, "by": by, "at": time.time()}
        if customer_id:
            self._per_customer[customer_id] = entry
        else:
            self._global = entry

    def release(self, by: str, customer_id: Optional[str] = None) -> None:
        if customer_id:
            self._per_customer.pop(customer_id, None)
        else:
            self._global = None

    def is_engaged(self, customer_id: str = "") -> bool:
        return bool(self._global or
                    (customer_id and customer_id in self._per_customer))

    def check(self, customer_id: str) -> Decision:
        if self._global:
            return Decision(BLOCK, ["kill switch engaged (global): %s"
                                    % self._global["reason"]])
        if customer_id in self._per_customer:
            return Decision(BLOCK, ["kill switch engaged for customer: %s"
                                    % self._per_customer[customer_id]["reason"]])
        return Decision(ALLOW, ["kill switch off"])


# --------------------------------------------------------------------------
# 4. OrderLog — har order / decision / error ka record, secret redacted
# --------------------------------------------------------------------------

_SECRET_WORDS = ("token", "secret", "password", "otp", "api_key", "apikey",
                 "private", "seed", "authorization", "signature", "cst")


def redact(obj: Any) -> Any:
    """Recursively mask anything that looks like a credential."""
    if isinstance(obj, dict):
        return {k: ("***REDACTED***" if any(w in k.lower() for w in _SECRET_WORDS)
                    else redact(v)) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [redact(v) for v in obj]
    return obj


class OrderLog:
    """Append-only audit log (in-memory + optional JSONL file).
    Production note: audit trail kam se kam 5 saal (SEBI algo framework)."""

    def __init__(self, path: Optional[str] = None) -> None:
        self.path = path
        self.entries: list = []

    def record(self, event: str, data: dict) -> dict:
        entry = {"ts": time.time(), "event": event, "data": redact(data)}
        self.entries.append(entry)
        if self.path:
            with open(self.path, "a", encoding="utf-8") as fh:
                fh.write(json.dumps(entry) + "\n")
        return entry


# --------------------------------------------------------------------------
# 5. GeoBlock — restricted suchi + India paper-only + default Disabled
# --------------------------------------------------------------------------

# Report 12 Dec 2026, section 3: onboarding band rakho.
RESTRICTED_COUNTRIES = {"IR", "KP", "CU", "RU", "BY", "BE"}   # Iran, North Korea,
# Cuba, Russia, Belarus, Belgium (retail leveraged OTC distribution banned)
RESTRICTED_REGIONS = {"crimea", "donetsk", "luhansk"}


class GeoBlock:
    """Country gate.

    * Restricted country/region: blocked in every mode, always.
    * India + forex/CFD + live: blocked (paper/education only).
    * LIVE anywhere: DISABLED, code taala. `approved_live_countries`
      mein naam hone se bhi live nahi khulta (14va module) — legal +
      broker likhit + owner approval ke baad alag jaancha badlaav
      chahiye. Aaj koi desh READY FOR LIVE nahi hai.
    * Demo/paper/testnet: allowed outside the restricted list, so
      integration testing can proceed without touching real money.
    """

    def __init__(self, approved_live_countries: Optional[set] = None) -> None:
        self.approved_live_countries = set(approved_live_countries or set())

    def check(self, country: str, product: str, mode: str,
              region: str = "") -> Decision:
        cc = (country or "").upper()
        if cc in RESTRICTED_COUNTRIES:
            return Decision(DISABLED, ["country %s is on the restricted list" % cc])
        if region and region.lower() in RESTRICTED_REGIONS:
            return Decision(DISABLED, ["region %s is on the restricted list" % region])
        if not cc:
            return Decision(BLOCK, ["customer country unknown: blocked until known"])
        if mode == "live":
            # 14va module: LIVE code mein taala hai. Approval record
            # (approved_live_countries) bhi is taale ko nahi kholta —
            # legal + broker likhit + owner approval ke baad alag,
            # jaancha hua badlaav hi live raasta banayega. India mein
            # offshore forex/CFD live waise bhi anumati-yogya nahi.
            if cc == "IN" and product in ("forex", "cfd"):
                return Decision(DISABLED,
                                ["India: offshore forex/CFD live not permitted; "
                                 "Bot India band hai manzoori tak"])
            return Decision(DISABLED,
                            ["live trading DISABLED for %s: code taala laga "
                             "hai, approval record bhi ise nahi kholta" % cc])
        # demo / paper / testnet
        return Decision(ALLOW, ["%s mode allowed for %s (no real money)"
                                % (mode, cc)])


# --------------------------------------------------------------------------
# 6. KeyVault — key suraksha design + demo implementation
# --------------------------------------------------------------------------
#
# PRODUCTION DESIGN (live se pehle anivarya):
#   * Envelope encryption: har customer key ek alag Data Encryption Key
#     (DEK) se AES-256-GCM mein band; DEK khud cloud KMS / HSM ke master
#     key se band. Master key kabhi code/env/file mein nahi.
#   * Key sirf order bhejne ke pal memory mein khulti hai, log/repr/API
#     response mein kabhi nahi dikhti. Customer kabhi bhi key radd kar
#     sakta hai; rotation par purani key turant bekaar.
#   * Withdrawal permission hamesha BAND — key jodte samay jaanch, ON
#     mile to key reject. IP whitelist jahan uplabdh, wahan anivarya.
#   * Password / OTP / private key / seed phrase KABHI store nahi —
#     ye fields vault mein ghusne hi nahi diye jate.
#   * Paisa hamesha customer ke broker/exchange account mein; Bot ke
#     paas funds kabhi nahi.
#
# DEMO IMPLEMENTATION below: standard-library only (HMAC-SHA256 keystream
# + encrypt-then-MAC) so tests run anywhere without installing packages.
# It proves the interface, tamper detection and redaction. It is NOT the
# production cipher — production must use AES-256-GCM via `cryptography`
# + KMS/HSM as designed above.

_FORBIDDEN_FIELDS = ("password", "otp", "private_key", "seed", "mnemonic",
                     "pin", "totp")


class KeyVaultError(Exception):
    pass


class KeyVault:
    def __init__(self, master_key: Optional[bytes] = None) -> None:
        # Demo: master key env se ya test ke liye diya gaya. Production: KMS.
        if master_key is None:
            env = os.environ.get("KABIR_VAULT_MASTER_KEY", "")
            master_key = env.encode() if env else secrets.token_bytes(32)
        if len(master_key) < 16:
            raise KeyVaultError("master key too short")
        self._master = master_key
        self._store: dict = {}   # (customer, broker) -> blob dict

    # -- demo cipher (see design note above) --
    def _keystream(self, nonce: bytes, length: int) -> bytes:
        out = b""
        counter = 0
        while len(out) < length:
            out += hmac.new(self._master, nonce + counter.to_bytes(4, "big"),
                            hashlib.sha256).digest()
            counter += 1
        return out[:length]

    def _encrypt(self, plaintext: bytes) -> dict:
        nonce = secrets.token_bytes(16)
        stream = self._keystream(nonce, len(plaintext))
        cipher = bytes(a ^ b for a, b in zip(plaintext, stream))
        tag = hmac.new(self._master, b"tag" + nonce + cipher,
                       hashlib.sha256).hexdigest()
        return {"nonce": nonce.hex(), "cipher": cipher.hex(), "tag": tag,
                "cipher_name": "DEMO-HMAC-STREAM (production: AES-256-GCM+KMS)"}

    def _decrypt(self, blob: dict) -> bytes:
        nonce = bytes.fromhex(blob["nonce"])
        cipher = bytes.fromhex(blob["cipher"])
        expected = hmac.new(self._master, b"tag" + nonce + cipher,
                            hashlib.sha256).hexdigest()
        if not hmac.compare_digest(expected, blob["tag"]):
            raise KeyVaultError("vault blob tampered or wrong master key")
        stream = self._keystream(nonce, len(cipher))
        return bytes(a ^ b for a, b in zip(cipher, stream))

    # -- public API --
    def store_key(self, customer_id: str, broker: str, api_key: str,
                  api_secret: str = "", permissions: Optional[dict] = None) -> None:
        for name in (api_key, api_secret):
            if not isinstance(name, str):
                raise KeyVaultError("key material must be text")
        perms = permissions or {}
        for field_name in perms:
            if any(bad in field_name.lower() for bad in _FORBIDDEN_FIELDS):
                raise KeyVaultError(
                    "field '%s' is never stored (password/OTP/private key)" % field_name)
        # Withdrawal OFF ka spasht saboot lazmi hai; saboot na mile
        # ya ON mile, dono haal mein key store nahi hogi.
        if not check_withdrawal_disabled(perms).allowed:
            raise KeyVaultError(
                "withdrawal permission OFF ka saboot nahi/ON hai: "
                "key rejected, withdrawal must stay OFF")
        payload = json.dumps({"api_key": api_key, "api_secret": api_secret}).encode()
        self._store[(customer_id, broker)] = self._encrypt(payload)

    def fetch_key(self, customer_id: str, broker: str) -> dict:
        blob = self._store.get((customer_id, broker))
        if blob is None:
            raise KeyVaultError("no key stored for %s/%s" % (customer_id, broker))
        return json.loads(self._decrypt(blob).decode())

    def revoke_key(self, customer_id: str, broker: str) -> None:
        self._store.pop((customer_id, broker), None)

    def __repr__(self) -> str:  # key kabhi print nahi hogi
        return "KeyVault(entries=%d, keys=***REDACTED***)" % len(self._store)


def check_withdrawal_disabled(permissions: dict) -> Decision:
    """Exchange/broker permission jaanch: withdrawal ON = reject,
    saboot hi na mile = WAIT (verified kabhi nahi mana jayega).
    Sirf spasht False/0/'false' hi OFF ka saboot hai."""
    if not isinstance(permissions, dict) or not permissions:
        return Decision(WAIT, ["withdrawal permission ka saboot "
                               "nahi mila: verified nahi"])
    seen_off = False
    for key in ("withdrawal", "enableWithdrawals", "withdraw",
                "canWithdraw", "enable_withdrawals", "withdrawals"):
        if key not in permissions:
            continue
        value = permissions.get(key)
        if value is False or value == 0 and not isinstance(value, bool) \
                or isinstance(value, str) and value.strip().lower() \
                in ("false", "off", "no", "0"):
            seen_off = True
        else:
            return Decision(BLOCK, ["withdrawal permission '%s' is ON "
                                    "ya aspasht: rejected" % key])
    if seen_off:
        return Decision(ALLOW, ["withdrawal permission OFF (saboot ke saath)"])
    return Decision(WAIT, ["withdrawal permission ka saboot nahi "
                           "mila: verified nahi"])


# --------------------------------------------------------------------------
# 7. OrderPipeline — sab gate ek kram mein
# --------------------------------------------------------------------------

class OrderPipeline:
    """Geo -> Consent -> Kill -> Risk -> Adapter. Koi bhi gate roke to
    adapter tak baat nahi jati, aur har kadam OrderLog mein likhta hai."""

    def __init__(self, geo: GeoBlock, consent: ConsentGate, kill: KillSwitch,
                 risk: RiskGuard, log: OrderLog) -> None:
        self.geo, self.consent, self.kill = geo, consent, kill
        self.risk, self.log = risk, log
        # Duplicate rok: (customer, broker, mode, client_order_id)
        # ek baar aaya to dobara kabhi adapter tak nahi jayega,
        # pehla faisla ALLOW ho ya BLOCK — naya order, nayi id.
        self._seen_client_order_ids: set = set()

    def submit(self, intent: OrderIntent, account: AccountState,
               adapter: Any, region: str = "",
               market_snapshot: Any = None,
               require_market_snapshot: bool = False,
               auto_on: bool = True,
               now: Optional[float] = None) -> dict:
        self.log.record("order_intent", asdict(intent))
        decision = intent.validate()
        # Duplicate client_order_id: sabse pehle, adapter se door.
        cid = str(intent.client_order_id or "").strip()
        if cid:
            key = (intent.customer_id, intent.broker, intent.mode, cid)
            if key in self._seen_client_order_ids:
                decision = decision.merge(Decision(BLOCK, [
                    "duplicate client_order_id %r: order dobara nahi "
                    "bheja jayega" % cid]))
            else:
                self._seen_client_order_ids.add(key)
        elif require_market_snapshot:
            # Engine raaste par id lazmi hai (duplicate rok bina
            # order nahi). Seedhi purani pipeline call par id na ho
            # to dedupe lagu nahi hota — report mein saaf likha hai.
            decision = decision.merge(Decision(BLOCK, [
                "client_order_id missing hai: duplicate rok bina order BLOCK"]))
        if not auto_on:
            decision = decision.merge(Decision(BLOCK, [
                "Auto Trading OFF hai: naya order BLOCK"]))
        decision = decision.merge(self.geo.check(intent.country, intent.product,
                                                 intent.mode, region))
        decision = decision.merge(self.consent.check(intent.customer_id,
                                                     intent.broker, intent.mode))
        decision = decision.merge(self.kill.check(intent.customer_id))
        # Market snapshot: diya gaya ho to hamesha jaancho; engine
        # raaste par lazmi hai. Stale/unverified/galat contract BLOCK.
        if market_snapshot is not None or require_market_snapshot:
            if market_snapshot is None:
                decision = decision.merge(Decision(BLOCK, [
                    "market snapshot missing hai: bina fresh verified "
                    "keemat order BLOCK"]))
            else:
                decision = decision.merge(market_snapshot.validate(
                    intent.instrument, now=now,
                    expected_contract_id=intent.contract_id,
                    quantity=intent.quantity,
                    prices=(intent.entry_price, intent.stop_loss_price,
                            intent.objective_price)))
                # Snapshot keemat aur entry keemat mein bada antar =
                # purani/galat keemat par sizing hua hai: BLOCK.
                if intent.entry_price is not None and \
                        isinstance(getattr(market_snapshot, "price", None),
                                   (int, float)) and \
                        math.isfinite(market_snapshot.price) and \
                        market_snapshot.price > 0:
                    drift = abs(market_snapshot.price - intent.entry_price) \
                        / market_snapshot.price
                    if drift > 0.02:
                        decision = decision.merge(Decision(BLOCK, [
                            "snapshot keemat %.6g aur entry keemat %.6g "
                            "mein 2%% se zyada antar: BLOCK"
                            % (market_snapshot.price, intent.entry_price)]))
        if decision.allowed:
            decision = decision.merge(self.risk.check(intent, account))
        self.log.record("gate_decision",
                        {"status": decision.status, "reasons": decision.reasons})
        if not decision.allowed:
            return {"status": decision.status, "reasons": decision.reasons,
                    "adapter_called": False}
        try:
            result = adapter.place_order(intent)
        except Exception as exc:  # adapter error bhi record hoga
            self.log.record("adapter_error", {"error": str(exc)})
            return {"status": "ERROR", "reasons": [str(exc)], "adapter_called": True}
        self.log.record("adapter_result", {"result": result})
        return {"status": result.get("status", "UNKNOWN"),
                "reasons": decision.reasons, "adapter_called": True,
                "result": result}

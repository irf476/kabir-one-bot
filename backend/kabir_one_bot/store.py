"""Backend database schema (SQLite) + credential vault design.

API keys/tokens: database mein sirf ciphertext + key_id rahega,
plaintext kabhi nahi. Asal encryption production mein KMS/Fernet
(cryptography library) se hoga — is machine par woh library nahi
hai, isliye Vault bina encryptor ke credential lene se mana karta
hai (fail-closed). Test mein nakli encryptor se ye saabit hota hai
ki plaintext store nahi hota. Keys code/log/chat mein kabhi nahi.
"""
from __future__ import annotations

import hashlib
import secrets
import sqlite3
import time
from typing import Callable, Optional

SCHEMA = """
CREATE TABLE IF NOT EXISTS customers (
    id TEXT PRIMARY KEY,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,       -- pbkdf2, plaintext kabhi nahi
    country TEXT NOT NULL,             -- KYC/server record se, client daave se nahi
    created_at REAL NOT NULL
);
CREATE TABLE IF NOT EXISTS consents (
    customer_id TEXT NOT NULL,
    kind TEXT NOT NULL,                -- auto_trading
    granted INTEGER NOT NULL,
    ts REAL NOT NULL
);
CREATE TABLE IF NOT EXISTS broker_connections (
    customer_id TEXT NOT NULL,
    broker TEXT NOT NULL,
    credential_ciphertext BLOB NOT NULL,  -- sirf ciphertext
    key_id TEXT NOT NULL,                 -- KMS key reference
    scopes TEXT NOT NULL,                 -- withdrawal scope kabhi nahi
    created_at REAL NOT NULL,
    PRIMARY KEY (customer_id, broker)
);
CREATE TABLE IF NOT EXISTS orders (
    client_order_id TEXT PRIMARY KEY,  -- idempotency
    customer_id TEXT NOT NULL,
    broker_order_id TEXT,
    symbol TEXT, side TEXT, quantity REAL,
    status TEXT, fill_price REAL, ts REAL
);
CREATE TABLE IF NOT EXISTS country_approvals (
    country TEXT PRIMARY KEY,
    status TEXT NOT NULL,              -- VERIFIED/PENDING/BLOCKED/OFF
    regulator TEXT, broker_name TEXT,
    broker_written_permission_ref TEXT,
    legal_opinion_ref TEXT, updated_at REAL
);
CREATE TABLE IF NOT EXISTS audit_log (
    ts REAL, actor TEXT, action TEXT, detail TEXT
);
"""


def hash_password(password: str, salt: bytes | None = None) -> str:
    salt = salt or secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 200_000)
    return f"pbkdf2${salt.hex()}${digest.hex()}"


def verify_password(password: str, stored: str) -> bool:
    try:
        _, salt_hex, digest_hex = stored.split("$")
    except ValueError:
        return False
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(),
                                 bytes.fromhex(salt_hex), 200_000)
    return secrets.compare_digest(digest.hex(), digest_hex)


class Vault:
    """Encrypted-at-rest credential storage (fail-closed).

    encryptor: bytes -> (ciphertext: bytes, key_id: str)
    Production: KMS envelope encryption / Fernet. Bina encryptor
    ke store() mana karega — plaintext girne ka raasta hi nahi.
    """
    def __init__(self, db: sqlite3.Connection,
                 encryptor: Optional[Callable] = None):
        self.db = db
        self.encryptor = encryptor

    def store(self, customer_id: str, broker: str, secret: bytes,
              scopes: tuple = ("trade", "read")) -> str:
        if any("withdraw" in s.lower() or "transfer" in s.lower()
               for s in scopes):
            raise ValueError("Withdrawal/transfer scope band hai")
        if self.encryptor is None:
            raise RuntimeError(
                "Encryptor (KMS/Fernet) configure nahi — credential "
                "store band hai, plaintext kabhi nahi rakhenge")
        ciphertext, key_id = self.encryptor(secret)
        if secret and secret in ciphertext:
            raise RuntimeError("Ciphertext mein plaintext dikha — roka gaya")
        self.db.execute(
            "INSERT OR REPLACE INTO broker_connections VALUES (?,?,?,?,?,?)",
            (customer_id, broker, ciphertext, key_id,
             ",".join(scopes), time.time()))
        self.db.commit()
        return f"vault:{customer_id}:{broker}"   # opaque reference


class Store:
    def __init__(self, path: str = ":memory:"):
        self.db = sqlite3.connect(path)
        self.db.executescript(SCHEMA)
        self.db.execute(
            "INSERT OR IGNORE INTO country_approvals VALUES "
            "('IN','BLOCKED','','','','',?)", (time.time(),))
        self.db.execute(
            "INSERT OR IGNORE INTO country_approvals VALUES "
            "('KE','PENDING','','','','',?)", (time.time(),))
        self.db.commit()
        self.vault = Vault(self.db)

    def register_customer(self, customer_id: str, email: str,
                          password: str, country: str) -> None:
        if country.strip().upper() == "IN":
            raise ValueError("India BLOCKED — registration band hai")
        self.db.execute("INSERT INTO customers VALUES (?,?,?,?,?)",
                        (customer_id, email, hash_password(password),
                         country.strip().upper(), time.time()))
        self.db.commit()

    def record_consent(self, customer_id: str, granted: bool) -> None:
        self.db.execute("INSERT INTO consents VALUES (?,?,?,?)",
                        (customer_id, "auto_trading", int(granted),
                         time.time()))
        self.db.commit()

    def record_order(self, customer_id: str, result, symbol: str,
                     side: str, quantity: float) -> None:
        self.db.execute(
            "INSERT OR IGNORE INTO orders VALUES (?,?,?,?,?,?,?,?,?)",
            (result.client_order_id, customer_id, result.broker_order_id,
             symbol, side, quantity, result.status.value,
             result.fill_price, time.time()))
        self.db.commit()

"""Account access with salted PBKDF2 password hashing and legacy migration."""

import hashlib
import hmac
import re
import secrets
import sqlite3

from utils.health_db import connection

_ITERATIONS = 310_000


def hash_password(password):
    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, _ITERATIONS)
    return f"pbkdf2_sha256${_ITERATIONS}${salt.hex()}${digest.hex()}"


def _verify(password, stored):
    if stored.startswith("pbkdf2_sha256$"):
        try:
            _, rounds, salt, digest = stored.split("$", 3)
            candidate = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), bytes.fromhex(salt), int(rounds)).hex()
            return hmac.compare_digest(candidate, digest), False
        except (ValueError, TypeError):
            return False, False
    # Existing installations used unsalted SHA-256. Verify once and upgrade at login.
    legacy = hashlib.sha256(password.encode("utf-8")).hexdigest()
    return hmac.compare_digest(legacy, stored), True


def register_user(full_name, email, password):
    name = " ".join(full_name.strip().split())
    address = email.strip().lower()
    if not name or len(name) > 100 or not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", address):
        return False
    if len(password) < 10 or len(password) > 256:
        return False
    try:
        with connection() as conn:
            conn.execute(
                "INSERT INTO users(full_name,email,password) VALUES(?,?,?)",
                (name, address, hash_password(password)),
            )
        return True
    except sqlite3.IntegrityError:
        return False


def login_user(email, password):
    with connection() as conn:
        row = conn.execute(
            "SELECT id,full_name,password FROM users WHERE email=?",
            (email.strip().lower(),),
        ).fetchone()
        if not row:
            return None
        valid, legacy = _verify(password, row["password"])
        if not valid:
            return None
        if legacy:
            conn.execute("UPDATE users SET password=? WHERE id=?", (hash_password(password), row["id"]))
        return row["id"], row["full_name"]

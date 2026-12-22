import hashlib
import hmac
import secrets
from database import connect_db


def hash_password(password):
    salt = secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 200000).hex()
    return f"{salt}${digest}"


def verify_password(password, stored):
    try:
        salt, expected = stored.split("$", 1)
    except (AttributeError, ValueError):
        return False
    actual = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 200000).hex()
    return hmac.compare_digest(actual, expected)


def create_user(username, password, role):
    username = (username or "").strip()
    if role not in {"admin", "faculty", "student"}:
        return False, "Choose a valid role."
    if not username or not password:
        return False, "Username and password are required."
    try:
        with connect_db() as conn:
            conn.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
                         (username, hash_password(password), role))
        return True, f"{role.title()} account created successfully."
    except Exception as exc:
        if "UNIQUE" in str(exc).upper():
            return False, "That username already exists."
        return False, "Could not create account. Please try again."


def authenticate_user(username, password, expected_role):
    with connect_db() as conn:
        user = conn.execute("SELECT password, role FROM users WHERE username = ?", ((username or "").strip(),)).fetchone()
    return bool(user and user["role"] == expected_role and verify_password(password or "", user["password"]))

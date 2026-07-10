from pathlib import Path
import hashlib
import json

def make_hash(password):
    return hashlib.sha256(str(password).encode("utf-8")).hexdigest()

def verify_password(password, hashed_password):
    return make_hash(password) == hashed_password

def load_users(db_path):
    db_path = Path(db_path)
    if not db_path.exists():
        return {}
    try:
        return json.loads(db_path.read_text(encoding="utf-8"))
    except Exception:
        return {}

def save_users(users, db_path):
    db_path = Path(db_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)
    db_path.write_text(json.dumps(users, indent=2), encoding="utf-8")

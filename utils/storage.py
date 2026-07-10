from pathlib import Path
from datetime import datetime
import json
import pandas as pd

def _safe_user(username):
    return "".join(c if c.isalnum() or c in "-_" else "_" for c in username)

def _history_file(history_dir, username):
    return Path(history_dir) / f"{_safe_user(username)}_history.json"

def append_history(history_dir, username, record):
    path = _history_file(history_dir, username)
    path.parent.mkdir(parents=True, exist_ok=True)
    history = []
    if path.exists():
        try:
            history = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            history = []
    record["timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    history.append(record)
    path.write_text(json.dumps(history, indent=2), encoding="utf-8")
    return path

def load_history(history_dir, username):
    path = _history_file(history_dir, username)
    if not path.exists():
        return []
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return []

def export_record(record, export_dir, prefix):
    export_dir = Path(export_dir)
    export_dir.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    json_path = export_dir / f"{prefix}_{timestamp}.json"
    csv_path = export_dir / f"{prefix}_{timestamp}.csv"
    json_path.write_text(json.dumps(record, indent=2), encoding="utf-8")
    pd.DataFrame([record]).to_csv(csv_path, index=False)
    return {"json": json_path, "csv": csv_path}

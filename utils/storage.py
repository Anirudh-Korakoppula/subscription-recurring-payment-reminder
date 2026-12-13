import json
from pathlib import Path


def load_json(file_path, default):
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.write_text(json.dumps(default, indent=4), encoding="utf-8")
        return default
    try:
        content = path.read_text(encoding="utf-8").strip()
        return json.loads(content) if content else default
    except json.JSONDecodeError as exc:
        raise RuntimeError(
            f"Could not read {path}. The JSON file may be damaged. "
            "Back it up and correct its format before running the application."
        ) from exc


def save_json(file_path, data):
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(data, indent=4), encoding="utf-8")
    temporary.replace(path)

import json
from pathlib import Path
from uuid import uuid4

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "evidence.json"


def _ensure_file() -> None:
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not DATA_FILE.exists():
        DATA_FILE.write_text("[]", encoding="utf-8")


def load_evidence() -> list[dict]:
    _ensure_file()
    try:
        data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except json.JSONDecodeError:
        return []


def add_evidence(source: str, text: str) -> dict:
    items = load_evidence()
    item = {"id": str(uuid4()), "source": source.strip(), "text": text.strip()}
    items.append(item)
    _ensure_file()
    DATA_FILE.write_text(json.dumps(items, indent=2, ensure_ascii=False), encoding="utf-8")
    return item

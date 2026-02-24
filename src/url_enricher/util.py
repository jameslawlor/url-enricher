import json
from pathlib import Path


def load_rdap_data() -> dict:
    path = Path(__file__).resolve().parent / "data" / "rdap.json"
    with open(path, encoding="utf-8") as f:
        return json.load(f)['services']
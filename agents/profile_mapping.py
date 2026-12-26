import json
from pathlib import Path


def load_factory_profile(profile_path: Path) -> dict:
    return json.loads(profile_path.read_text(encoding="utf-8"))

from __future__ import annotations

import json
from pathlib import Path


def overrides_root(factory_root: Path) -> Path:
    return factory_root / "factory" / "agent-library" / "profile-overrides"


def load_profile_overrides(factory_root: Path, profile_id: str) -> dict:
    path = overrides_root(factory_root) / f"{profile_id}.json"
    if not path.exists():
        return {
            "profile": profile_id,
            "preferred_keywords": {},
            "blocked_keywords": {"global": []},
            "preferred_categories": [],
            "blocked_categories": [],
            "manual_role_overrides": {},
            "minimum_score": 40,
            "warning_score": 60,
        }
    return json.loads(path.read_text(encoding="utf-8"))

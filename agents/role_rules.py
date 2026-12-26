from __future__ import annotations

import json
from pathlib import Path

from factory.agents.taxonomy import taxonomy_paths


def load_role_quality_rules(factory_root: Path) -> dict:
    path = taxonomy_paths(factory_root)["rules"]
    return json.loads(path.read_text(encoding="utf-8"))


def get_profile_role_rules(factory_root: Path, profile_id: str) -> dict:
    rules = load_role_quality_rules(factory_root)
    return rules.get("profiles", {}).get(profile_id, {"allowed_families": [], "blocked_families": [], "roles": {}})


def get_role_rule(factory_root: Path, profile_id: str, role: str, default_minimum: int = 40, default_warning: int = 60) -> dict:
    profile_rules = get_profile_role_rules(factory_root, profile_id)
    role_rule = profile_rules.get("roles", {}).get(role, {})
    return {
        "required_families": role_rule.get("required_families", []),
        "preferred_families": role_rule.get("preferred_families", []),
        "blocked_families": role_rule.get("blocked_families", profile_rules.get("blocked_families", [])),
        "minimum_score": role_rule.get("minimum_score", default_minimum),
        "warning_score": role_rule.get("warning_score", default_warning),
        "allowed_families": profile_rules.get("allowed_families", []),
    }

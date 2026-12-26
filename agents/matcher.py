from __future__ import annotations

import json
from pathlib import Path

from factory.agents.overrides import load_profile_overrides
from factory.agents.quality import validate_selected_team
from factory.agents.reports import write_match_report
from factory.agents.role_rules import get_profile_role_rules, get_role_rule
from factory.agents.scoring import score_candidate
from factory.agents.taxonomy import load_taxonomy
from factory.profiles.registry import get_profile


def _load_index(factory_root: Path) -> dict:
    path = factory_root / "factory" / "agent-library" / "agency-index.json"
    return json.loads(path.read_text(encoding="utf-8"))


def _candidate_pool(index: dict) -> list[dict]:
    return [entry for entry in index.get("entries", []) if entry.get("source") == "the-agency"]


def match_profile_agents(factory_root: Path, profile_id: str, project_root: Path | None = None) -> dict:
    profile = get_profile(profile_id)
    overrides = load_profile_overrides(factory_root, profile_id)
    taxonomy = load_taxonomy(factory_root)
    profile_rules = get_profile_role_rules(factory_root, profile_id)
    index = _load_index(factory_root)
    candidates = _candidate_pool(index)
    roles = []
    blocked_candidates: list[str] = []
    selected_team = []
    summary_warnings: list[str] = []
    used_paths: set[str] = set()

    minimum_score = int(overrides.get("minimum_score", 40))
    warning_score = int(overrides.get("warning_score", 60))

    for role_spec in profile.get("recommended_agents", []):
        role = role_spec.get("role")
        if not role:
            continue
        role_rule = get_role_rule(factory_root, profile_id, role, minimum_score, warning_score)
        scored = []
        for candidate in candidates:
            if candidate.get("path") in used_paths:
                continue
            families = taxonomy.get("agent_families", {}).get(candidate.get("name", ""), [])
            result = score_candidate(role, candidate, profile, overrides, role_rule, families)
            if result["blocked"]:
                blocked_candidates.append(f"{role}: {candidate.get('name')} ({', '.join(result['warnings'])})")
            scored.append(result)
        scored.sort(key=lambda item: item["score"], reverse=True)
        best = scored[0] if scored else None
        best_unblocked = next((item for item in scored if not item["blocked"]), None)
        selected = None
        warnings = []
        role_minimum = int(role_rule.get("minimum_score", minimum_score))
        role_warning = int(role_rule.get("warning_score", warning_score))
        if best_unblocked and best_unblocked["score"] >= role_minimum:
            selected = best_unblocked
        elif best_unblocked:
            selected = best_unblocked
            warnings.append("fallback selected below role minimum score")
        elif best:
            selected = best
            warnings.append("fallback selected despite blocked/low-quality match")
        else:
            warnings.append("no candidates available")

        role_result = {
            "role": role,
            "selected_agent": selected["candidate"]["name"] if selected else None,
            "source": selected["candidate"].get("source", "agency") if selected else "agency",
            "score": selected["score"] if selected else 0,
            "quality": selected["quality"] if selected else "bad",
            "families": selected["families"] if selected else [],
            "rule_status": "OK" if selected and selected["score"] >= role_minimum and not selected["blocked"] else "WARNING",
            "reasons": selected["reasons"] if selected else [],
            "warnings": (selected["warnings"] if selected else []) + warnings,
            "alternatives": [
                {
                    "name": item["candidate"]["name"],
                    "score": item["score"],
                    "quality": item["quality"],
                }
                for item in [entry for entry in scored if entry is not selected][:3]
            ],
            "candidate": selected["candidate"] if selected else None,
        }
        if role_result["score"] < role_warning:
            role_result["warnings"].append("score below warning threshold")
            role_result["rule_status"] = "WARNING"
        if selected and any(family in role_rule.get("blocked_families", []) for family in selected["families"]):
            role_result["warnings"].append("rejected blocked family academic/creative threshold violated")
            role_result["rule_status"] = "FAILED"
        if selected and role_rule.get("required_families") and not any(family in selected["families"] for family in role_rule.get("required_families", [])):
            role_result["warnings"].append("missing required family")
            role_result["rule_status"] = "FAILED"
        if selected and selected["score"] < role_minimum:
            role_result["warnings"].append("below role minimum score")
            role_result["rule_status"] = "WARNING"
        roles.append(role_result)
        if selected:
            used_paths.add(selected["candidate"]["path"])
            selected_team.append(
                {
                    "id": role,
                    "name": selected["candidate"]["name"],
                    "source": "agency",
                    "path": selected["candidate"]["path"],
                    "role": role,
                    "status": "available",
                    "score": selected["score"],
                    "quality": selected["quality"],
                    "families": selected["families"],
                    "rule_status": role_result["rule_status"],
                    "role_minimum_score": role_minimum,
                    "role_warning_score": role_warning,
                    "reasons": selected["reasons"],
                    "warnings": role_result["warnings"],
                }
            )
        if role_result["warnings"]:
            summary_warnings.extend([f"{role}: {warning}" for warning in role_result["warnings"]])

    good_matches = sum(1 for item in roles if item["quality"] in {"excellent", "good"})
    weak_matches = sum(1 for item in roles if item["quality"] in {"weak", "bad"})
    team_quality = validate_selected_team(selected_team, minimum_score, profile_rules.get("roles", {}))
    result = {
        "profile": profile,
        "overrides": overrides,
        "taxonomy": {"generated_at": taxonomy.get("generated_at"), "unclassified": len(taxonomy.get("unclassified", []))},
        "roles": roles,
        "team": selected_team,
        "blocked_candidates": blocked_candidates[:40],
        "summary": {
            "roles_total": len(roles),
            "good_matches": good_matches,
            "weak_matches": weak_matches,
            "blocked_total": len(blocked_candidates),
            "warnings": summary_warnings + team_quality["warnings"] + team_quality["failures"],
            "team_quality": team_quality["status"],
        },
    }
    if project_root is not None:
        report_paths = write_match_report(project_root, profile_id, result)
        result["report_paths"] = report_paths
    return result

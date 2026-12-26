from __future__ import annotations


def quality_from_score(score: int) -> str:
    if score >= 85:
        return "excellent"
    if score >= 70:
        return "good"
    if score >= 60:
        return "acceptable"
    if score >= 40:
        return "weak"
    return "bad"


def validate_selected_team(team: list[dict], minimum_score: int = 40, role_rules: dict | None = None) -> dict:
    warnings: list[str] = []
    failures: list[str] = []
    seen_names: set[str] = set()
    role_rules = role_rules or {}
    for item in team:
        role = item.get("id", "unknown")
        name = item.get("name", "")
        score = int(item.get("score", 0) or 0)
        quality = item.get("quality", quality_from_score(score))
        rule = role_rules.get(role, {})
        min_score = int(rule.get("minimum_score", minimum_score))
        required_families = set(rule.get("required_families", []))
        blocked_families = set(rule.get("blocked_families", []))
        families = set(item.get("families", []))
        if not name:
            failures.append(f"{role}: missing agent")
            continue
        if name in seen_names:
            warnings.append(f"{role}: duplicate agent {name}")
        seen_names.add(name)
        if any("blocked" in warning.lower() for warning in item.get("warnings", [])):
            failures.append(f"{role}: blocked keyword/category for {name}")
        elif blocked_families.intersection(families):
            failures.append(f"{role}: blocked family {'/'.join(sorted(blocked_families.intersection(families)))}")
        elif required_families and not required_families.intersection(families):
            failures.append(f"{role}: missing required family")
        elif score < min_score or quality == "bad":
            failures.append(f"{role}: bad match {name} ({score})")
        elif quality == "weak":
            warnings.append(f"{role}: weak match {name} ({score})")
    status = "OK"
    if failures:
        status = "FAILED"
    elif warnings:
        status = "WARNING"
    return {"status": status, "warnings": warnings, "failures": failures}

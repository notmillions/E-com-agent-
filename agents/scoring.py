from __future__ import annotations

from factory.agents.quality import quality_from_score
from factory.agents.role_rules import get_role_rule


def _contains_any(haystack: str, values: list[str]) -> list[str]:
    hits = []
    lowered = haystack.lower()
    for value in values:
        if value and value.lower() in lowered:
            hits.append(value)
    return hits


def score_candidate(role: str, candidate: dict, profile: dict, overrides: dict, role_rule: dict | None = None, families: list[str] | None = None) -> dict:
    haystack = " ".join(
        [
            candidate.get("name", ""),
            candidate.get("path", ""),
            candidate.get("description_excerpt", ""),
            candidate.get("detected_category", ""),
        ]
    ).lower()
    score = 0
    reasons: list[str] = []
    warnings: list[str] = []
    blocked = False

    role_keywords = [item.lower() for item in overrides.get("preferred_keywords", {}).get(role, [])]
    global_blocked = [item.lower() for item in overrides.get("blocked_keywords", {}).get("global", [])]
    role_blocked = [item.lower() for item in overrides.get("blocked_keywords", {}).get(role, [])]
    preferred_categories = [item.lower() for item in overrides.get("preferred_categories", [])]
    blocked_categories = [item.lower() for item in overrides.get("blocked_categories", [])]
    category = candidate.get("detected_category", "").lower()
    name = candidate.get("name", "")
    manual_names = overrides.get("manual_role_overrides", {}).get(role, [])
    role_rule = role_rule or {}
    families = families or []

    if name in manual_names:
        score += 55
        reasons.append("manual role override")
    if role in haystack:
        score += 20
        reasons.append(f"matched role keyword {role}")
    if role.replace("_", " ") in candidate.get("name", "").lower():
        score += 18
        reasons.append("agent name contains role")
    hits = _contains_any(haystack, role_keywords)
    if hits:
        score += min(30, len(hits) * 10)
        reasons.append(f"matched preferred keyword(s): {', '.join(hits[:3])}")
    if category in preferred_categories:
        score += 15
        reasons.append(f"matched preferred category {category}")
    required_families = role_rule.get("required_families", [])
    preferred_families = role_rule.get("preferred_families", [])
    blocked_families = role_rule.get("blocked_families", [])
    allowed_families = role_rule.get("allowed_families", [])
    if any(family in families for family in required_families):
        score += 20
        reasons.append(f"matched required family {', '.join([family for family in families if family in required_families][:2])}")
    if any(family in families for family in preferred_families):
        score += 10
        reasons.append(f"matched preferred family {', '.join([family for family in families if family in preferred_families][:2])}")
    if allowed_families and not any(family in families for family in allowed_families):
        score -= 25
        warnings.append("outside allowed profile families")
    blocked_family_hits = [family for family in families if family in blocked_families]
    if blocked_family_hits:
        score -= 60
        blocked = True
        warnings.append(f"blocked family: {', '.join(blocked_family_hits)}")

    profile_id = profile.get("id", "")
    if profile_id in {"code_factory", "saas_factory"}:
        eng_hits = _contains_any(haystack, ["engineering", "software", "frontend", "backend", "security", "devops", "architect"])
        if eng_hits:
            score += 12
            reasons.append("matched engineering/software terms")
    if profile_id == "design_factory":
        design_hits = _contains_any(haystack, ["design", "ux", "brand", "visual"])
        if design_hits:
            score += 12
            reasons.append("matched design terms")

    if category in blocked_categories:
        score -= 45
        blocked = True
        warnings.append(f"blocked category: {category}")
    blocked_hits = _contains_any(haystack, global_blocked)
    if blocked_hits:
        score -= 55
        blocked = True
        warnings.append(f"blocked keyword(s): {', '.join(blocked_hits[:3])}")
    role_blocked_hits = _contains_any(haystack, role_blocked)
    if role_blocked_hits:
        score -= 45
        blocked = True
        warnings.append(f"role-blocked keyword(s): {', '.join(role_blocked_hits[:3])}")

    if candidate.get("source") != "the-agency":
        score -= 20
        warnings.append("non-agency source")
    if category in {"academic", "arts"} and profile_id in {"code_factory", "saas_factory"}:
        score -= 35
        blocked = True
        warnings.append("obvious profile mismatch")
    if category == "design" and role in {"backend", "devops"}:
        score -= 20
        warnings.append("role/category mismatch")
    if category == "academic" and role in {"frontend", "architect", "backend", "devops"}:
        score -= 40
        warnings.append("role/category mismatch")

    score = max(0, min(100, score))
    quality = quality_from_score(score)
    return {
        "candidate": candidate,
        "score": score,
        "quality": quality,
        "reasons": reasons,
        "warnings": warnings,
        "blocked": blocked,
        "families": families,
    }

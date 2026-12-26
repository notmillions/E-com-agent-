from __future__ import annotations

import json
from pathlib import Path

from factory.tasks.events import utc_now


def matching_paths(project_root: Path) -> dict[str, Path]:
    root = project_root / ".factory" / "agents" / "matching"
    stamp = utc_now().replace(":", "").replace("-", "")
    return {
        "root": root,
        "markdown": root / f"agent-match-report-{stamp}.md",
        "json": root / f"agent-match-report-{stamp}.json",
    }


def write_match_report(project_root: Path, profile_id: str, result: dict) -> dict[str, Path]:
    paths = matching_paths(project_root)
    paths["root"].mkdir(parents=True, exist_ok=True)
    payload = {
        "project": project_root.name,
        "profile": profile_id,
        "generated_at": utc_now(),
        "summary": result.get("summary", {}),
        "roles": result.get("roles", []),
        "blocked_candidates": result.get("blocked_candidates", []),
    }
    paths["json"].write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    summary = result.get("summary", {})
    lines = [
        f"# Agent Match Report - {project_root.name} / {profile_id}",
        "",
        "## Summary",
        "",
        f"- profile: `{profile_id}`",
        f"- agents required: `{summary.get('roles_total', 0)}`",
        f"- good matches: `{summary.get('good_matches', 0)}`",
        f"- weak matches: `{summary.get('weak_matches', 0)}`",
        f"- blocked candidates: `{summary.get('blocked_total', 0)}`",
        "",
        "## Selected Team",
        "",
    ]
    for item in result.get("roles", []):
        lines.append(f"- **{item['role']}** -> `{item.get('selected_agent', 'none')}` | score `{item.get('score', 0)}` | quality `{item.get('quality', 'unknown')}` | families `{', '.join(item.get('families', [])) or 'none'}` | rule `{item.get('rule_status', 'unknown')}`")
    lines.extend(["", "## Role-by-role Matching", ""])
    for item in result.get("roles", []):
        lines.extend(
            [
                f"### {item['role']}",
                "",
                f"- selected: `{item.get('selected_agent', 'none')}`",
                f"- score: `{item.get('score', 0)}`",
                f"- quality: `{item.get('quality', 'unknown')}`",
                f"- families: `{', '.join(item.get('families', [])) or 'none'}`",
                f"- rule_status: `{item.get('rule_status', 'unknown')}`",
                f"- reasons: {', '.join(item.get('reasons', [])) or 'none'}",
                f"- warnings: {', '.join(item.get('warnings', [])) or 'none'}",
                "- alternatives:",
            ]
        )
        for alt in item.get("alternatives", [])[:3]:
            lines.append(f"  - `{alt['name']}` | score `{alt['score']}` | quality `{alt['quality']}`")
        lines.append("")
    lines.extend(["## Warnings", ""])
    warnings = summary.get("warnings", [])
    lines.extend([f"- {warning}" for warning in warnings] or ["- none"])
    lines.extend(["", "## Blocked Candidates", ""])
    lines.extend([f"- {item}" for item in result.get("blocked_candidates", [])] or ["- none"])
    lines.extend(["", "## Recommendations", ""])
    recommendation = "Review weak matches and consider manual overrides for any role below warning threshold."
    lines.append(f"- {recommendation}")
    paths["markdown"].write_text("\n".join(lines) + "\n", encoding="utf-8")
    return paths

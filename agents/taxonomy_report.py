from __future__ import annotations

from pathlib import Path

from factory.agents.taxonomy import taxonomy_paths


def write_taxonomy_report(factory_root: Path, taxonomy: dict) -> Path:
    path = taxonomy_paths(factory_root)["report"]
    lines = [
        "# Agent Taxonomy Report",
        "",
        f"- generated_at: `{taxonomy.get('generated_at')}`",
        f"- total_agents: `{taxonomy.get('total_agents', 0)}`",
        f"- unclassified: `{len(taxonomy.get('unclassified', []))}`",
        "",
        "## Families",
        "",
    ]
    weak = []
    for family, payload in taxonomy.get("families", {}).items():
        count = len(payload.get("agents", []))
        lines.append(f"- **{family}**: `{count}`")
        if count == 0:
            weak.append(family)
    lines.extend(["", "## Unclassified", ""])
    lines.extend([f"- {name}" for name in taxonomy.get("unclassified", [])] or ["- none"])
    lines.extend(["", "## Weak Families", ""])
    lines.extend([f"- {name}" for name in weak] or ["- none"])
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path

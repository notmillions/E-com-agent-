from __future__ import annotations

import json
from pathlib import Path

from factory.tasks.events import utc_now

FAMILY_KEYWORDS = {
    "engineering": ["engineering", "developer", "frontend", "backend", "software", "code", "devops", "sre", "architect"],
    "design": ["design", "ux", "ui", "brand", "visual"],
    "product": ["product", "requirements", "scope", "prioritizer", "roadmap"],
    "marketing_growth": ["marketing", "growth", "copy", "seo", "content", "campaign"],
    "commerce": ["ecommerce", "sales", "offer", "pricing", "finance", "customer", "billing", "payments"],
    "data": ["data", "analytics", "database", "pipeline", "notebook", "dashboard"],
    "automation": ["automation", "workflow", "api", "browser", "playwright", "ops", "integration"],
    "ai_agent": ["agent", "ai", "llm", "tool", "memory", "eval", "mcp"],
    "game": ["game", "world", "narrative", "unreal", "asset", "level", "gameplay"],
    "qa_security": ["qa", "testing", "security", "review", "auditor", "reality checker", "validator"],
    "academic": ["academic", "anthropologist", "geographer", "historian", "philosopher"],
    "creative": ["poet", "writer", "storyteller", "artist", "whimsy"],
}


def taxonomy_root(factory_root: Path) -> Path:
    return factory_root / "factory" / "agent-library" / "taxonomy"


def taxonomy_paths(factory_root: Path) -> dict[str, Path]:
    root = taxonomy_root(factory_root)
    return {
        "root": root,
        "taxonomy": root / "agent-taxonomy.json",
        "rules": root / "role-quality-rules.json",
        "report": root / "taxonomy-report.md",
    }


def _load_index(factory_root: Path) -> dict:
    path = factory_root / "factory" / "agent-library" / "agency-index.json"
    return json.loads(path.read_text(encoding="utf-8"))


def classify_agent(entry: dict) -> list[str]:
    filename = Path(entry.get("path", "")).name
    haystack = " ".join(
        [entry.get("name", ""), filename, entry.get("description_excerpt", ""), entry.get("detected_category", "")]
    ).lower()
    families = [family for family, keywords in FAMILY_KEYWORDS.items() if any(keyword in haystack for keyword in keywords)]
    if not families and entry.get("detected_category") == "support":
        families = ["commerce"]
    return sorted(set(families))


def build_agent_taxonomy(factory_root: Path) -> dict:
    paths = taxonomy_paths(factory_root)
    paths["root"].mkdir(parents=True, exist_ok=True)
    index = _load_index(factory_root)
    families_payload = {family: {"keywords": keywords, "agents": []} for family, keywords in FAMILY_KEYWORDS.items()}
    unclassified = []
    agent_families = {}
    for entry in index.get("entries", []):
        if entry.get("source") != "the-agency":
            continue
        families = classify_agent(entry)
        agent_families[entry["name"]] = families
        if not families:
            unclassified.append(entry["name"])
            continue
        for family in families:
            families_payload[family]["agents"].append(entry["name"])
    payload = {
        "version": "1.0",
        "generated_at": utc_now(),
        "total_agents": len([entry for entry in index.get("entries", []) if entry.get("source") == "the-agency"]),
        "families": families_payload,
        "agent_families": agent_families,
        "unclassified": sorted(unclassified),
    }
    paths["taxonomy"].write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return payload


def load_taxonomy(factory_root: Path) -> dict:
    paths = taxonomy_paths(factory_root)
    if not paths["taxonomy"].exists():
        return build_agent_taxonomy(factory_root)
    return json.loads(paths["taxonomy"].read_text(encoding="utf-8"))

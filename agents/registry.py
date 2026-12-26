import json
from pathlib import Path


def _title_from_name(path: Path) -> str:
    return path.stem.replace("-", " ").replace("_", " ").title()


def _excerpt(path: Path, max_lines: int = 5) -> str:
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except UnicodeDecodeError:
        return ""
    clean = [line.strip() for line in lines if line.strip()]
    return " ".join(clean[:max_lines])[:240]


def list_agents(factory_root: Path) -> dict:
    agency_root = factory_root / "factory" / "agent-library" / "agency-agents"
    custom_root = factory_root / "factory" / "agents"
    agency_files = sorted(
        p for p in agency_root.rglob("*.md") if p.is_file() and p.name.upper() not in {"README.md", "SECURITY.md", "CONTRIBUTING.md", "CONTRIBUTING_ZH-CN.MD"}
    )
    custom_files = sorted(p for p in custom_root.glob("*.md") if p.is_file())
    return {
        "agency_root": agency_root,
        "custom_root": custom_root,
        "agency_files": agency_files,
        "custom_files": custom_files,
        "total": len(agency_files) + len(custom_files),
    }


def build_agent_index(factory_root: Path) -> dict:
    roots = list_agents(factory_root)
    entries = []
    for source_name, source_path, paths in [
        ("the-agency", roots["agency_root"], roots["agency_files"]),
        ("custom", roots["custom_root"], roots["custom_files"]),
    ]:
        for path in paths:
            relative = path.relative_to(source_path)
            category = relative.parts[0] if len(relative.parts) > 1 else "root"
            entries.append(
                {
                    "name": _title_from_name(path),
                    "path": str(path.relative_to(factory_root)).replace("\\", "/"),
                    "detected_category": category,
                    "source": source_name,
                    "description_excerpt": _excerpt(path),
                }
            )

    payload = {
        "total": len(entries),
        "agency_total": len(roots["agency_files"]),
        "custom_total": len(roots["custom_files"]),
        "entries": entries,
    }
    index_path = factory_root / "factory" / "agent-library" / "agency-index.json"
    index_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return {"index_path": index_path, "payload": payload}

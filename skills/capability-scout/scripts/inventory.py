#!/usr/bin/env python3
"""List local skills and connectors. Read-only, no network.

Usage: inventory.py [skills_dir] [connectors_dir]
Defaults: ./skills and ./connectors (relative to the current directory).
"""
import json
import sys
from pathlib import Path


def inventory(base: Path):
    items = []
    if not base.exists():
        return items
    for child in sorted(base.iterdir()):
        if child.is_dir():
            items.append({
                "name": child.name,
                "has_skill_md": (child / "SKILL.md").exists(),
                "has_skill_yaml": (child / "skill.yaml").exists(),
                "has_connector_md": (child / "CONNECTOR.md").exists(),
                "scripts": sorted(p.name for p in (child / "scripts").glob("*"))
                if (child / "scripts").exists() else [],
            })
    return items


def main() -> int:
    skills_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("skills")
    connectors_dir = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("connectors")
    print(json.dumps({
        "skills": inventory(skills_dir),
        "connectors": inventory(connectors_dir),
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

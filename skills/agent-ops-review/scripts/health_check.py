#!/usr/bin/env python3
"""Check skill structure completeness. Read-only, no network.

Usage: health_check.py [skills_dir]   (default: ./skills)
Reports which skill folders have both SKILL.md and skill.yaml,
and how large each SKILL.md is (oversized skills tax every context).
"""
import json
import sys
from pathlib import Path


def main() -> int:
    base = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("skills")
    skills = []
    if base.exists():
        for child in sorted(base.iterdir()):
            if child.is_dir():
                md = child / "SKILL.md"
                skills.append({
                    "name": child.name,
                    "complete": md.exists() and (child / "skill.yaml").exists(),
                    "skill_md_bytes": md.stat().st_size if md.exists() else 0,
                })
    print(json.dumps({"skills": skills}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

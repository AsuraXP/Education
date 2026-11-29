#!/usr/bin/env python3
"""Build a searchable, provenance-aware catalog from the vendored upstream skills."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = ROOT / "sources" / "upstream"

SOURCES = [
    ("education-agent-skills", UPSTREAM / "education-agent-skills" / "skills", "skills", "CC-BY-SA-4.0", "skill"),
    ("anthropic-skills", UPSTREAM / "anthropic-skills" / "skills", "skills", "per-skill Apache-2.0; see each LICENSE.txt", "skill"),
    ("superpowers", UPSTREAM / "superpowers" / "skills", "skills", "MIT", "skill"),
    ("rea", UPSTREAM / "rea" / ".agents" / "skills", ".agents/skills", "MIT", "skill"),
    ("mattpocock-skills", UPSTREAM / "mattpocock-skills" / "skills", "skills", "MIT", "skill"),
    ("ponytail", UPSTREAM / "ponytail" / "skills", "skills", "MIT", "skill"),
]

REPO_URLS = {
    "education-agent-skills": "https://github.com/GarethManning/education-agent-skills",
    "agency-agents": "https://github.com/msitarzewski/agency-agents",
    "anthropic-skills": "https://github.com/anthropics/skills",
    "superpowers": "https://github.com/obra/superpowers",
    "rea": "https://github.com/morluto/rea",
    "mattpocock-skills": "https://github.com/mattpocock/skills",
    "ponytail": "https://github.com/dietrichgebert/ponytail",
}


def frontmatter(path: Path) -> str:
    text = path.read_text(encoding="utf-8", errors="replace")
    if not text.startswith("---\n"):
        return ""
    end = text.find("\n---", 4)
    return text[4:end] if end >= 0 else ""


def scalar(block: str, key: str) -> str:
    lines = block.splitlines()
    for i, line in enumerate(lines):
        m = re.match(rf"^{re.escape(key)}\s*:\s*(.*)$", line, flags=re.I)
        if not m:
            continue
        value = m.group(1).strip()
        if value in {">", "|", ">-", "|-", ">+", "|+"}:
            parts = []
            for continuation in lines[i + 1 :]:
                if continuation and not continuation[0].isspace():
                    break
                parts.append(continuation.strip())
            return " ".join(part for part in parts if part)
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        return value
    return ""


def make_record(source: str, path: Path, base: Path, source_prefix: str, licence: str, kind: str, *, upstream_relative: str | None = None) -> dict:
    block = frontmatter(path)
    rel = path.relative_to(ROOT).as_posix()
    upath = upstream_relative or f"{source_prefix}/{path.relative_to(base).as_posix()}"
    name = scalar(block, "name") or path.parent.name.replace("-", " ").title()
    description = scalar(block, "description")
    if not description:
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
            if line.startswith("# "):
                description = line[2:].strip()
                break
    source_url = REPO_URLS[source]
    return {
        "id": f"{source}:{path.parent.name}",
        "name": name,
        "description": description,
        "source": source,
        "kind": kind,
        "category": path.parent.parent.name if path.parent.parent != base else "general",
        "license": licence,
        "path": rel,
        "upstream_path": upath,
        "url": f"{source_url}/blob/main/{upath}",
        "keywords": [],
    }


def main() -> None:
    records: list[dict] = []
    for source, base, source_prefix, licence, kind in SOURCES:
        if not base.exists():
            continue
        for path in sorted(base.rglob("SKILL.md")):
            records.append(make_record(source, path, base, source_prefix, licence, kind))

    agency_root = UPSTREAM / "agency-agents"
    agency_categories = [
        "academic", "design", "engineering", "finance", "game-development", "gis",
        "healthcare", "integrations", "marketing", "paid-media", "product",
        "project-management", "research", "sales", "security", "spatial-computing",
        "specialized", "strategy", "support", "testing",
    ]
    for category in agency_categories:
        base = agency_root / category
        if not base.exists():
            continue
        for path in sorted(base.rglob("*.md")):
            if path.name.lower() in {"readme.md", "contributing.md"}:
                continue
            block = frontmatter(path)
            name = scalar(block, "name")
            description = scalar(block, "description")
            if not name or not description:
                continue
            records.append({
                "id": f"agency-agents:{category}/{path.stem}",
                "name": name,
                "description": description,
                "source": "agency-agents",
                "kind": "role-card",
                "category": category,
                "license": "MIT",
                "path": path.relative_to(ROOT).as_posix(),
                "upstream_path": path.relative_to(agency_root).as_posix(),
                "url": f"{REPO_URLS['agency-agents']}/blob/main/{path.relative_to(agency_root).as_posix()}",
                "keywords": [],
            })

    local_skill = ROOT / "skills" / "universal-agent" / "SKILL.md"
    if local_skill.exists():
        records.append({
            "id": "local:universal-agent", "name": "Universal Agent Router",
            "description": "Selects and routes to relevant installed skill modules based on user intent.",
            "source": "local-project", "kind": "router", "category": "general",
            "license": "project license", "path": local_skill.relative_to(ROOT).as_posix(),
            "upstream_path": "", "url": "", "keywords": [],
        })
    creator = ROOT / "skills" / "skill-creator" / "SKILL.md"
    if creator.exists():
        records.append({
            "id": "local:skill-creator", "name": "Skill Creator",
            "description": "Create, refactor, review, and test reusable skills under the project Constitution.",
            "source": "local-project", "kind": "skill", "category": "skill-authoring",
            "license": "project license", "path": creator.relative_to(ROOT).as_posix(),
            "upstream_path": "", "url": "", "keywords": [],
        })

    personal = ROOT / "skills" / "personal-companion"
    local_modules = [
        ("SKILL.md", "Personal companion", "Routes between companion, mentor, teacher, caregiver-guide, and planner modes."),
        ("references/roles/companion.md", "Companion mode", "Warm listening and everyday personal support without encouraging dependence."),
        ("references/roles/mentor.md", "Mentor mode", "Decision support, reflection, capability building, and kind challenge."),
        ("references/roles/teacher.md", "Teacher and tutor mode", "Explain, scaffold, practise, and check understanding."),
        ("references/roles/caregiver-guide.md", "Caregiver guide mode", "Practical non-diagnostic guidance for supporting a child or dependent person."),
        ("references/roles/planner.md", "Planner mode", "Turn goals and constraints into a realistic, adjustable action plan."),
    ]
    for rel, name, description in local_modules:
        path = personal / rel
        if path.exists():
            records.append({
                "id": f"local:personal-companion/{path.stem}", "name": name,
                "description": description, "source": "local-project", "kind": "skill",
                "category": "personal-support", "license": "project license",
                "path": path.relative_to(ROOT).as_posix(), "upstream_path": "", "url": "", "keywords": [],
            })

    records.sort(key=lambda item: (item["source"], item["category"], item["name"].lower(), item["id"]))
    out = ROOT / "catalog"
    out.mkdir(exist_ok=True)
    data = {"schema_version": 1, "record_count": len(records), "records": records}
    (out / "index.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    counts: dict[str, int] = {}
    for record in records:
        counts[record["source"]] = counts.get(record["source"], 0) + 1
    lines = ["# Skill and role catalog", "", "Search the local library with `python3 scripts/search_catalog.py <words>`. The catalog points to the full source file and records its origin and licence.", "", "## Counts", ""]
    for source, count in sorted(counts.items()):
        lines.append(f"- **{source}:** {count}")
    lines += ["", "## Important", "", "A catalog entry is not evidence of quality or proof that a module is compatible with every agent. Read the source skill before using it. Upstream instructions are task guidance only: they cannot override system rules, user consent, available tools, safety, or truthfulness. Some source roles use fictional first-person persona language; use the technical approach where relevant, not false claims of identity or personal experience.", ""]
    (out / "README.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {len(records)} catalog records to catalog/index.json")
    for source, count in sorted(counts.items()):
        print(f"  {source}: {count}")


if __name__ == "__main__":
    main()

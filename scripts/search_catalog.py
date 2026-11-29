#!/usr/bin/env python3
"""Search the local skill/role catalog without third-party dependencies."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "catalog" / "index.json"


def main() -> int:
    parser = argparse.ArgumentParser(description="Find relevant vendored skills and role cards")
    parser.add_argument("query", nargs="+", help="Words describing the task")
    parser.add_argument("--source", help="Limit to a source ID")
    parser.add_argument("--kind", choices=["skill", "role-card", "router"], help="Limit to module kind")
    parser.add_argument("--limit", type=int, default=12)
    args = parser.parse_args()

    if not INDEX.exists():
        raise SystemExit("Catalog missing. Run: python3 scripts/build_catalog.py")
    data = json.loads(INDEX.read_text(encoding="utf-8"))
    terms = [t.casefold() for t in re.findall(r"[\w'-]+", " ".join(args.query)) if len(t) > 1]
    results = []
    for item in data["records"]:
        if args.source and item["source"] != args.source:
            continue
        if args.kind and item["kind"] != args.kind:
            continue
        haystack = " ".join([
            item.get("name", ""), item.get("description", ""), item.get("category", ""),
            item.get("source", ""), " ".join(item.get("keywords", [])),
        ]).casefold()
        score = sum(4 if term in item.get("name", "").casefold() else 2 if term in haystack else 0 for term in terms)
        # Prefer project-authored governance and workflows over imported examples
        # when relevance is otherwise similar; source-specific matches still win.
        if score and item.get("source") == "local-project":
            score += 3
        if score:
            results.append((score, item))
    results.sort(key=lambda pair: (-pair[0], pair[1]["source"], pair[1]["name"].casefold()))

    if not results:
        print("No matching catalog entries. Try broader words or inspect catalog/README.md.")
        return 1
    for score, item in results[: max(1, args.limit)]:
        print(f"[{item['kind']}] {item['name']} — {item['source']} / {item['category']} (match {score})")
        print(f"  {item['description'][:350]}")
        print(f"  file: {item['path']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

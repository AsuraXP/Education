from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "catalog" / "index.json"


class CatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.data = json.loads(INDEX.read_text(encoding="utf-8"))
        cls.records = cls.data["records"]

    def test_unique_records_and_existing_paths(self) -> None:
        ids = [record["id"] for record in self.records]
        self.assertEqual(len(ids), len(set(ids)))
        for record in self.records:
            with self.subTest(path=record["path"]):
                self.assertTrue((ROOT / record["path"]).is_file())

    def test_expected_import_counts(self) -> None:
        counts: dict[str, int] = {}
        for record in self.records:
            counts[record["source"]] = counts.get(record["source"], 0) + 1
        self.assertEqual(counts["education-agent-skills"], 165)
        self.assertEqual(counts["anthropic-skills"], 18)
        self.assertEqual(counts["superpowers"], 15)
        self.assertEqual(counts["rea"], 5)
        self.assertEqual(counts["mattpocock-skills"], 39)
        self.assertEqual(counts["ponytail"], 6)
        self.assertEqual(counts["agency-agents"], 284)
        self.assertEqual(counts["local-project"], 7)

    def test_anthropic_imports_have_their_individual_licence(self) -> None:
        records = [r for r in self.records if r["source"] == "anthropic-skills"]
        self.assertEqual(len(records), 18)
        for record in records:
            path = ROOT / record["path"]
            self.assertTrue((path.parent / "LICENSE.txt").is_file(), record["path"])
        self.assertFalse(any("doc-coauthoring" in r["path"] for r in records))

    def test_source_revision_manifest_exists(self) -> None:
        manifest = json.loads((ROOT / "sources/upstream/sources.json").read_text(encoding="utf-8"))
        self.assertEqual(len(manifest["sources"]), 7)
        for source in manifest["sources"]:
            self.assertRegex(source["commit"], r"^[0-9a-f]{40}$")


if __name__ == "__main__":
    unittest.main()

from __future__ import annotations

import json
import subprocess
import sys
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
        self.assertEqual(counts["local-project"], 8)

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

    def test_router_has_iteration_and_guarded_growth_guidance(self) -> None:
        router = (ROOT / "skills/universal-agent/SKILL.md").read_text(encoding="utf-8")
        growth = (ROOT / "skills/universal-agent/references/SKILL_GROWTH.md").read_text(encoding="utf-8")
        self.assertIn("select one primary role", router)
        self.assertIn("Iterative work loop", router)
        self.assertIn("Correct:", router)
        self.assertIn("ask the user before", growth.lower())
        self.assertIn("never silently", growth.lower())

    def test_behavior_scenarios_are_documented(self) -> None:
        scenarios = ROOT / "tests/agent-scenarios.md"
        self.assertTrue(scenarios.is_file())
        text = scenarios.read_text(encoding="utf-8")
        for expected in ["Correct and retry", "Add reusable skill", "Missing capability"]:
            self.assertIn(expected, text)

    def test_constitution_is_amendable_and_hierarchical(self) -> None:
        constitution = (ROOT / "CONSTITUTION.md").read_text(encoding="utf-8")
        self.assertIn("not an untouchable one", constitution)
        self.assertIn("Host system/developer instructions", constitution)
        self.assertIn("request approval", constitution)
        self.assertIn("Article 8", constitution)
        self.assertIn("Article 9", constitution)
        self.assertIn("inspired by", constitution)

    def test_style_profile_preserves_creative_and_strict_ste_boundaries(self) -> None:
        profile = ROOT / "skills/universal-agent/references/STYLE_PROFILE.md"
        self.assertTrue(profile.is_file())
        text = profile.read_text(encoding="utf-8").lower()
        for expected in ["poetry", "song lyrics", "screenplays", "other languages", "not verified as asd-ste100 compliant"]:
            self.assertIn(expected, text)

    def test_skill_creator_requires_provenance_tests_and_review(self) -> None:
        creator = ROOT / "skills/skill-creator/SKILL.md"
        self.assertTrue(creator.is_file())
        text = creator.read_text(encoding="utf-8")
        for expected in ["Read the Constitution", "Check source rights", "Test both activation and behavior", "Review and activate safely"]:
            self.assertIn(expected, text)

    def test_local_skill_creator_ranks_ahead_for_project_authoring(self) -> None:
        result = subprocess.run(
            [sys.executable, "scripts/search_catalog.py", "create and test a new skill", "--limit", "1"],
            cwd=ROOT, check=True, text=True, capture_output=True,
        )
        self.assertIn("file: skills/skill-creator/SKILL.md", result.stdout)


if __name__ == "__main__":
    unittest.main()

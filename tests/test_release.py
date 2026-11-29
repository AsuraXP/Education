from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("build_release", ROOT / "scripts/build_release.py")
assert SPEC and SPEC.loader
build_release = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(build_release)


class ReleaseTests(unittest.TestCase):
    def test_archive_excludes_generated_and_credential_paths(self) -> None:
        for name in ["dist/package.zip", "__pycache__/x.pyc", ".git/config", ".env", "nested/.netrc"]:
            with self.subTest(path=name):
                self.assertTrue(build_release.is_excluded(Path(name)))

    def test_archive_keeps_project_instructions_and_sources(self) -> None:
        for name in ["AGENTS.md", "CONSTITUTION.md", "catalog/index.json", "skills/universal-agent/SKILL.md"]:
            with self.subTest(path=name):
                self.assertFalse(build_release.is_excluded(Path(name)))
                self.assertTrue((ROOT / name).is_file())

    def test_sha256_is_deterministic(self) -> None:
        self.assertEqual(build_release.sha256(b"education"), build_release.sha256(b"education"))
        self.assertNotEqual(build_release.sha256(b"education"), build_release.sha256(b"universal agent"))


if __name__ == "__main__":
    unittest.main()

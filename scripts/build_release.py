#!/usr/bin/env python3
"""Build a verified, self-contained workspace ZIP from this repository."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE_ROOT = "education-universal-agent"


def git_output(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def current_paths() -> list[Path]:
    raw = subprocess.check_output(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"], cwd=ROOT
    )
    paths = []
    for item in raw.decode("utf-8").split("\0"):
        if not item:
            continue
        path = Path(item)
        if is_excluded(path) or not (ROOT / path).is_file():
            continue
        paths.append(path)
    return sorted(set(paths), key=lambda p: p.as_posix())


def is_excluded(path: Path) -> bool:
    parts = set(path.parts)
    if parts.intersection({".git", "dist", "__pycache__", ".pytest_cache", ".mypy_cache"}):
        return True
    if path.suffix in {".pyc", ".pyo"}:
        return True
    if path.name == ".netrc" or path.name == ".npmrc" or path.name.startswith(".env"):
        return True
    return False


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def build(output: Path, *, allow_dirty: bool = False) -> tuple[int, int]:
    status = git_output("status", "--porcelain", "--untracked-files=normal")
    if status and not allow_dirty:
        raise RuntimeError("Refusing to package a dirty worktree. Commit changes or use --allow-dirty for a test bundle.")

    paths = current_paths()
    required = {"README.md", "AGENTS.md", "CONSTITUTION.md", "catalog/index.json", "skills/universal-agent/SKILL.md"}
    present = {p.as_posix() for p in paths}
    missing = sorted(required - present)
    if missing:
        raise RuntimeError("Required release files are missing: " + ", ".join(missing))

    commit = git_output("rev-parse", "HEAD")
    manifest_files = []
    file_bytes: dict[Path, bytes] = {}
    for path in paths:
        data = (ROOT / path).read_bytes()
        file_bytes[path] = data
        manifest_files.append({"path": path.as_posix(), "size": len(data), "sha256": sha256(data)})
    manifest = {
        "schema_version": 1,
        "repository": "AsuraXP/Education",
        "source_commit": commit,
        "contains_uncommitted_work": bool(status),
        "file_count": len(manifest_files),
        "files": manifest_files,
    }
    manifest_bytes = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8")

    output = output if output.is_absolute() else ROOT / output
    output.parent.mkdir(parents=True, exist_ok=True)
    temp = output.with_suffix(output.suffix + ".tmp")
    try:
        with zipfile.ZipFile(temp, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
            archive.writestr(f"{ARCHIVE_ROOT}/RELEASE-MANIFEST.json", manifest_bytes)
            for path, data in file_bytes.items():
                archive.writestr(f"{ARCHIVE_ROOT}/{path.as_posix()}", data)
        with zipfile.ZipFile(temp, "r") as archive:
            bad = archive.testzip()
            if bad:
                raise RuntimeError(f"ZIP integrity check failed at {bad}")
            names = set(archive.namelist())
            for required_path in required:
                if f"{ARCHIVE_ROOT}/{required_path}" not in names:
                    raise RuntimeError(f"Release archive is missing {required_path}")
            for record in manifest_files:
                member = f"{ARCHIVE_ROOT}/{record['path']}"
                if sha256(archive.read(member)) != record["sha256"]:
                    raise RuntimeError(f"Checksum mismatch for {record['path']}")
        os.replace(temp, output)
    finally:
        if temp.exists():
            temp.unlink()
    return len(paths), output.stat().st_size


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("dist/education-universal-agent.zip"))
    parser.add_argument("--allow-dirty", action="store_true", help="Include working-tree changes for local testing; not for releases")
    args = parser.parse_args()
    try:
        count, size = build(args.output, allow_dirty=args.allow_dirty)
    except (OSError, subprocess.CalledProcessError, RuntimeError) as exc:
        print(f"Release build failed: {exc}", file=sys.stderr)
        return 1
    out = args.output if args.output.is_absolute() else ROOT / args.output
    print(f"Built {out.relative_to(ROOT) if out.is_relative_to(ROOT) else out} ({count} files, {size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Build the installable ZIP: one top folder named after the skill, holding only skill files.

Usage: python3 scripts/package_skill.py <skill folder> <output.zip>
"""
import argparse
import re
from pathlib import Path
from zipfile import ZIP_STORED, ZipFile, ZipInfo

# Only these are shipped. Notes, keys, dist/, tests/ and README.md stay out by default.
TOP_FILES = ("SKILL.md", "UECS-STANDARD.md", "LICENSE")
FOLDERS = ("agents", "evals", "references", "scripts", "templates")
SUFFIXES = {".md", ".py", ".yaml", ".jsonl"}


def collect(skill):
    """Return (files to ship, files in the shipped folders that are left out)."""
    found = [skill / name for name in TOP_FILES]
    found += [p for folder in FOLDERS for p in (skill / folder).rglob("*") if "__pycache__" not in p.parts]
    # Sort by text, because Windows ignores case when it sorts paths.
    files = sorted((p for p in found if p.is_file()), key=lambda p: p.relative_to(skill).as_posix())
    for path in files:
        if not path.resolve().is_relative_to(skill):
            raise SystemExit(f"Refusing to package a link to a file outside the skill: {path}")

    def ships(path):
        hidden = any(part.startswith(".") for part in path.relative_to(skill).parts)
        return not hidden and (path.suffix in SUFFIXES or path.name == "LICENSE")

    return [p for p in files if ships(p)], [p for p in files if not ships(p)]


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("skill_dir", type=Path)
    parser.add_argument("output_zip", type=Path)
    args = parser.parse_args()
    skill, output = args.skill_dir.resolve(), args.output_zip.resolve()
    if not (skill / "SKILL.md").is_file():
        raise SystemExit(f"No SKILL.md in {skill}")
    if output.suffix != ".zip" or any(output.is_relative_to(skill / f) for f in FOLDERS):
        raise SystemExit("Output must be a .zip file outside the skill's own folders, for example dist/uecs.zip")
    name = re.search(r"(?m)^name:\s*([a-z0-9-]+)\s*$", (skill / "SKILL.md").read_text(encoding="utf-8"))
    if not name:
        raise SystemExit("SKILL.md has no valid name")

    shipped, skipped = collect(skill)
    output.parent.mkdir(parents=True, exist_ok=True)
    # The same commit gives the same bytes on every computer, so anyone can rebuild the ZIP and
    # compare hashes: fixed date, LF line endings, one host system, and no compression.
    with ZipFile(output, "w", compression=ZIP_STORED) as zf:
        for path in shipped:
            info = ZipInfo(f"{name.group(1)}/{path.relative_to(skill).as_posix()}", date_time=(1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            zf.writestr(info, path.read_bytes().replace(b"\r\n", b"\n"))
    with ZipFile(output) as zf:
        if zf.testzip():
            raise SystemExit("ZIP integrity check failed")
    for path in skipped:
        print(f"Left out: {path.relative_to(skill).as_posix()}")
    print(f"ZIP verified: {output} ({len(shipped)} files)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

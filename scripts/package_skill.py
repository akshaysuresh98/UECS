#!/usr/bin/env python3
"""Create and verify a portable ZIP with one top-level skill folder."""
import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("skill_dir", type=Path)
    parser.add_argument("output_zip", type=Path)
    args = parser.parse_args()
    skill, output = args.skill_dir.resolve(), args.output_zip.resolve()
    if not skill.is_dir() or skill == output.parent or skill in output.parents:
        raise SystemExit("Invalid skill/output path")
    output.parent.mkdir(parents=True, exist_ok=True)
    # Skip hidden paths (.git, .github, .DS_Store) and caches so a packaged
    # git checkout does not ship repo metadata; README.md is for GitHub
    # readers, not the agent, so it stays out of the skill bundle.
    def keep(p):
        rel = p.relative_to(skill)
        return (p.is_file() and "__pycache__" not in rel.parts
                and not any(part.startswith(".") for part in rel.parts)
                and rel.as_posix() != "README.md")
    paths = sorted(p for p in skill.rglob("*") if keep(p))
    with ZipFile(output, "w", compression=ZIP_DEFLATED, compresslevel=9) as zf:
        for path in paths:
            name = f"{skill.name}/{path.relative_to(skill).as_posix()}"
            info = ZipInfo(name, date_time=(2026, 12, 15, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            zf.writestr(info, path.read_bytes())
    with ZipFile(output) as zf:
        if zf.testzip() or any(not n.startswith(skill.name + "/") for n in zf.namelist()):
            raise SystemExit("ZIP integrity or top-level folder check failed")
    print(f"ZIP verified: {output} ({len(paths)} files)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

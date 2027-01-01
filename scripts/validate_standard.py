#!/usr/bin/env python3
"""Validate the UECS standard's catalogue, generated checklist, and local Markdown links.

Exit codes: 0 = valid; 1 = integrity failure; 2 = validation could not complete.
This checks specification integrity only; it does not execute product assurance tests.
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote

sys.dont_write_bytecode = True
import build_signoff  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_TOTAL = 269
EXPECTED_ORIGINAL = 74
EXPECTED_CATEGORIES = {
    "CORE": 27, "SEC": 45, "PERF": 23, "OPS": 27, "UX": 13,
    "DATA": 20, "AI": 43, "COST": 15, "RE": 12, "GOV": 16,
    "ABUSE": 15, "LAUNCH": 9, "ARCH": 4,
}
LINK = re.compile(r'(?<!!)\[[^\]]*\]\(\s*<?([^\s)>]+)>?(?:\s+["\'][^)]*)?\)')
FENCE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")


def heading_anchors(text: str) -> set[str]:
    anchors: set[str] = set()
    counts: Counter[str] = Counter()
    fenced = None
    for line in text.splitlines():
        fence = FENCE.match(line)
        if fence:
            marker = fence.group(1)
            if fenced is None:
                fenced = marker[0]
            elif marker[0] == fenced and len(marker) >= 3:
                fenced = None
            continue
        if fenced:
            continue
        match = re.match(r"^\s{0,3}#{1,6}\s+(.+?)\s*#*\s*$", line)
        if not match:
            continue
        value = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", match.group(1)).replace("`", "").lower()
        base = re.sub(r"[^\w\- ]", "", value).strip().replace(" ", "-")
        counts[base] += 1
        anchors.add(base if counts[base] == 1 else f"{base}-{counts[base] - 1}")
    return anchors


def markdown_files(root: Path) -> list[Path]:
    ignored = {".git", ".venv", "venv", "node_modules", "__pycache__"}
    return [p for p in root.rglob("*.md") if not any(part in ignored for part in p.parts)]


def check_links(root: Path) -> list[str]:
    errors: list[str] = []
    docs = markdown_files(root)
    text_by_path = {}
    for path in docs:
        try:
            text_by_path[path.resolve()] = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"{path.relative_to(root)}: cannot read UTF-8 Markdown: {exc}")
    anchor_cache = {p: heading_anchors(t) for p, t in text_by_path.items()}
    for path, body in text_by_path.items():
        rel = path.relative_to(root)
        fenced = None
        for line_no, line in enumerate(body.splitlines(), 1):
            marker = FENCE.match(line)
            if marker:
                token = marker.group(1)
                if fenced is None:
                    fenced = token[0]
                elif token[0] == fenced and len(token) >= 3:
                    fenced = None
                continue
            if fenced:
                continue
            # Ignore HTML comments and inline code for link detection.
            line = re.sub(r"<!--.*?-->", "", line)
            line = re.sub(r"`+.*?`+", "", line)
            for target in LINK.findall(line):
                target = unquote(target)
                if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I) or target.startswith(("//", "/")):
                    continue
                file_part, sep, anchor = target.partition("#")
                destination = (path.parent / file_part).resolve() if file_part else path
                if not destination.is_file():
                    errors.append(f"{rel}:{line_no}: broken local link: {target}")
                elif sep and destination.suffix.lower() in {".md", ".markdown"}:
                    if destination not in anchor_cache:
                        try:
                            anchor_cache[destination] = heading_anchors(destination.read_text(encoding="utf-8"))
                        except (OSError, UnicodeError):
                            errors.append(f"{rel}:{line_no}: cannot inspect link target: {target}")
                            continue
                    if anchor.lower() not in anchor_cache[destination]:
                        errors.append(f"{rel}:{line_no}: missing heading anchor: {target}")
    return errors


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    try:
        categories = build_signoff.parse(root)
    except (OSError, ValueError) as exc:
        return [f"catalogue parse failed: {exc}"]

    seen: Counter[str] = Counter()
    counts: dict[str, int] = {}
    original = added = 0
    for _, filename, tests in categories:
        prefix = next(prefix for name, prefix in build_signoff.CATEGORIES if name == filename)
        counts[prefix] = len(tests)
        for test in tests:
            seen[test["id"]] += 1
            if test["added"]:
                added += 1
            else:
                original += 1
    duplicates = sorted(test_id for test_id, count in seen.items() if count > 1)
    if duplicates:
        errors.append("duplicate test IDs: " + ", ".join(duplicates))
    if sum(counts.values()) != EXPECTED_TOTAL:
        errors.append(f"expected {EXPECTED_TOTAL} tests, found {sum(counts.values())}")
    if original != EXPECTED_ORIGINAL:
        errors.append(f"expected {EXPECTED_ORIGINAL} original tests, found {original}")
    if added != EXPECTED_TOTAL - EXPECTED_ORIGINAL:
        errors.append(f"expected {EXPECTED_TOTAL - EXPECTED_ORIGINAL} added tests, found {added}")
    for prefix, expected in EXPECTED_CATEGORIES.items():
        actual = counts.get(prefix, 0)
        if actual != expected:
            errors.append(f"{prefix}: expected {expected} tests, found {actual}")

    errors.extend(build_signoff.problems(root))
    errors.extend(check_links(root))

    readme = root / "README.md"
    if readme.is_file():
        text = readme.read_text(encoding="utf-8")
        if not re.search(r"\b269\s+tests\b", text):
            errors.append("README.md: test-count statement must report 269 tests")
        if not re.search(r"AI and agentic systems\\s*\\|\\s*43\\b", text, re.I):
            errors.append("README.md: category summary must report 43 AI and agentic tests")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="UECS repository root")
    args = parser.parse_args()
    try:
        errors = validate(args.root.resolve())
    except Exception as exc:  # unexpected validator failure is never a pass
        print(f"VALIDATION ERROR: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2
    if errors:
        print(f"UECS specification integrity: FAIL ({len(errors)} issue(s))")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"UECS specification integrity: PASS ({EXPECTED_TOTAL} unique tests; {len(EXPECTED_CATEGORIES)} categories; checklist and local links in sync)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

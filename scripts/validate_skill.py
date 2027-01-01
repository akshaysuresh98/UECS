#!/usr/bin/env python3
"""Check a UECS skill folder: files, frontmatter, links, sources, test catalogue, and eval cases.

Usage: python3 scripts/validate_skill.py [skill folder]

The folder is read as data. No code from it is imported or run, so this is safe to
point at a copy you do not trust yet.
"""
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # leave no __pycache__ behind in the skill
import build_signoff  # noqa: E402  this script's own neighbour, never the checked folder's copy

REQUIRED = [
    "SKILL.md", "UECS-STANDARD.md", "LICENSE", "agents/openai.yaml",
    "agents/adversarial-qa-breaker.md", "agents/redteam-spec-reviewer.md", "agents/repo-spec-reconciler.md",
    "references/assessment-method.md", "references/universal-engineering.md",
    "references/security.md", "references/reliability-testing-deployment.md",
    "references/ai-agents.md", "references/ai-built-apps.md", "references/automation-workflows.md",
    "references/code-reading.md", "references/steps-approvals-billing.md",
    "references/steps-data-tenancy.md", "references/steps-ssrf-parsing.md",
    "references/reverse-engineering.md", "references/source-register.md",
    "references/test-catalogue.md", "references/coverage-map.md",
    *(f"references/{name}" for name, _ in build_signoff.CATEGORIES),
    "templates/assessment.md", "templates/threat-model.md", "templates/source-audit.md",
    "templates/signoff-checklist.md",
    "scripts/build_signoff.py", "scripts/check_sources.py", "scripts/package_skill.py",
    "scripts/validate_skill.py", "scripts/audit_common.py", "scripts/audit_ci_supply_chain.py",
    "scripts/audit_db_and_network_static.py", "scripts/audit_licenses.py", "scripts/audit_repo_topology.py",
    "scripts/audit_spec_integrity.py",
    "evals/cases.jsonl", "evals/rubric.md", "evals/results.md",
]
FOLDERS = ("agents", "evals", "references", "templates")
LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
FENCE_RE = re.compile(r"(?ms)^```.*?^```")


def read(path):
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def documents(root):
    return sorted([*root.glob("*.md"), *(p for d in FOLDERS for p in (root / d).rglob("*.md"))])


def anchors(text):
    """The link targets GitHub gives to each heading."""
    found, seen = set(), {}
    for heading in re.findall(r"(?m)^#{1,6}\s+(.+?)\s*$", FENCE_RE.sub("", text)):
        plain = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading).lower()
        slug = re.sub(r"[^\w\- ]", "", plain).replace(" ", "-")
        seen[slug] = seen.get(slug, -1) + 1
        found.add(f"{slug}-{seen[slug]}" if seen[slug] else slug)
    return found


def check_frontmatter(root):
    text = read(root / "SKILL.md")
    if not text.startswith("---\n") or text.count("---\n") < 2:
        return ["SKILL.md lacks YAML frontmatter"]
    front = text.split("---\n", 2)[1]
    name = re.search(r"(?m)^name:\s*(\S+)\s*$", front)
    description = re.search(r"(?m)^description:\s*(\S.*)$", front)
    errors = []
    # Agent Skills specification: name 1-64 lower-case letters, digits and single hyphens,
    # matching its folder; description 1-1024 characters; no XML tags in either.
    if not name or len(name.group(1)) > 64 or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name.group(1)):
        errors.append("skill name must be 1-64 lower-case letters, digits, and single hyphens")
    elif root.name != name.group(1) and not (root / ".git").exists():
        # A git clone may keep the repository's name; package_skill.py names the folder correctly.
        errors.append(f"folder must be called {name.group(1)} to install as a skill, not {root.name}")
    if not description:
        errors.append("skill description missing")
    elif len(description.group(1).strip()) > 1024:
        errors.append("skill description exceeds 1024 characters")
    if re.search(r"<[A-Za-z/][^>]*>", front):
        errors.append("frontmatter must not contain XML tags")
    if len(text.splitlines()) > 500:
        errors.append("SKILL.md exceeds 500 lines; move detail to references/")
    skill = re.search(r'(?m)^\s+version:\s*"?([\d.]+)"?\s*$', front)
    standard = re.search(r"\*\*Standard version:\*\*\s*([\d.]+)", read(root / "UECS-STANDARD.md"))
    if not skill or not standard or skill.group(1) != standard.group(1):
        errors.append(f"version differs: SKILL.md {skill and skill.group(1)}, "
                      f"UECS-STANDARD.md {standard and standard.group(1)}")
    return errors


def check_openai_yaml(root):
    body = read(root / "agents/openai.yaml")
    return [f"openai.yaml missing {key}" for key in
            ("display_name:", "short_description:", "default_prompt:", "$uecs") if key not in body]


def check_links(root):
    errors = []
    for doc in documents(root):
        where = doc.relative_to(root).as_posix()
        for target in LINK_RE.findall(FENCE_RE.sub("", read(doc))):
            if target.startswith(("https://", "http://", "mailto:")):
                continue
            path, _, anchor = target.partition("#")
            dest = (doc.parent / path).resolve() if path else doc
            if not dest.is_relative_to(root):
                errors.append(f"{where}: link leaves the skill folder: {target}")
            elif not dest.exists():
                errors.append(f"{where}: broken link: {target}")
            elif anchor and anchor not in anchors(read(dest)):
                errors.append(f"{where}: no such heading: {target}")
    return errors


def check_sources(root):
    body = read(root / "references/source-register.md")
    errors, seen = [], set()
    if not re.search(r"Audit date: \d{4}-\d\d-\d\d", body):
        errors.append("source register has no audit date")
    test_prefixes = {prefix for _, prefix in build_signoff.CATEGORIES}
    for line in body.splitlines():
        if not line.startswith("|") or line.startswith(("| ID |", "|---")):
            continue
        cells = [c.strip() for c in line.split("|")]
        source = cells[1]
        if len(cells) != 6 or not all(cells[1:5]):
            errors.append(f"source {source} needs 4 filled cells")
        elif "](https://" not in cells[2]:
            errors.append(f"source {source} has no link")
        if source in seen:
            errors.append(f"source ID {source} is used twice")
        if source.split("-")[0] in test_prefixes:
            errors.append(f"source ID {source} looks like a test ID; use another prefix")
        seen.add(source)
    return errors


def check_evals(root):
    """Return (errors, number of cases)."""
    cases, errors = [], []
    for n, line in enumerate(read(root / "evals/cases.jsonl").splitlines(), 1):
        try:
            cases.append(json.loads(line))
        except json.JSONDecodeError as exc:
            errors.append(f"invalid eval JSON line {n}: {exc}")
    if len(cases) < 10 or not any(c.get("should_trigger") is False for c in cases):
        errors.append("evals need 10+ cases and a negative control")
    if len({c.get("id") for c in cases}) != len(cases):
        errors.append("eval IDs must be unique")
    if any(not all(k in c for k in ("id", "should_trigger", "prompt", "expected")) for c in cases):
        errors.append("eval case missing required fields")
    return errors, len(cases)


def check_numbers(root, categories, case_count):
    """Numbers typed into the documents must match the catalogue and the eval file."""
    total = sum(len(tests) for _, _, tests in categories)
    errors = []

    def expect(doc, what, stated, actual):
        if stated != str(actual):
            errors.append(f"{doc} says {stated} {what}; there are {actual}")

    for doc in ("README.md", "SKILL.md", "UECS-STANDARD.md"):  # README is not in the installed skill
        text = read(root / doc)
        for n in re.findall(r"\b(\d{3})(?: named)? tests\b", text):
            expect(doc, "tests", n, total)
        for n in re.findall(r"\b(\d+) were added\b", text):
            expect(doc, "added tests", n, total - build_signoff.ORIGINAL_TESTS)
        for n in re.findall(r"\((\d+) cases\b", text):
            expect(doc, "eval cases", n, case_count)
        row = r"(?m)^\| (\d+) \| ([^|]+) \| (\d+)(?: \((\d+) \+ (\d+)\))?"
        for number, label, n, old, new in re.findall(row, text):
            if int(number) <= len(categories):
                tests = categories[int(number) - 1][2]
                added = sum(t["added"] for t in tests)
                expect(doc, f"tests under {label.strip()}", n, len(tests))
                if old:
                    expect(doc, f"original tests under {label.strip()}", old, len(tests) - added)
                    expect(doc, f"added tests under {label.strip()}", new, added)
    catalogue = read(root / "references/test-catalogue.md")
    for _, _, tests in categories:
        span = f"{tests[0]['id']} to {tests[-1]['id']}"
        if span not in catalogue:
            errors.append(f"test-catalogue.md should say {span}")
    return errors


def check_test_ids(root, categories):
    known = {t["id"] for _, _, tests in categories for t in tests}
    prefixes = "|".join(prefix for _, prefix in build_signoff.CATEGORIES)
    pattern = re.compile(rf"(?<![\w-])(?:{prefixes})-\d\d\b")
    return [f"{doc.relative_to(root).as_posix()} mentions {test_id}, which does not exist"
            for doc in [*documents(root), root / "evals/cases.jsonl"]
            for test_id in sorted(set(pattern.findall(read(doc))) - known)]


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]).resolve()
    errors = [f"missing file: {p}" for p in REQUIRED if not (root / p).is_file()]
    eval_errors, case_count = check_evals(root)
    errors += (check_frontmatter(root) + check_openai_yaml(root) + check_links(root)
               + check_sources(root) + eval_errors)
    catalogue_errors = build_signoff.problems(root)
    errors += catalogue_errors
    tests = 0
    if not any(e.startswith("test catalogue:") for e in catalogue_errors):
        categories = build_signoff.parse(root)
        tests = sum(len(t) for _, _, t in categories)
        errors += check_numbers(root, categories, case_count) + check_test_ids(root, categories)
    if errors:
        print("UECS validation: FAIL")
        print("\n".join("- " + e for e in errors))
        return 1
    print(f"UECS validation: PASS ({len(REQUIRED)} files, links and headings, source register, "
          f"{tests} tests in sync with the sign-off checklist, {case_count} eval cases)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

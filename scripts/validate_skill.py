#!/usr/bin/env python3
"""Dependency-free structural validator for the UECS Codex skill."""
import json
import re
import sys
from pathlib import Path

REQUIRED = ["SKILL.md", "UECS-STANDARD.md", "agents/openai.yaml",
"references/assessment-method.md", "references/universal-engineering.md",
"references/security.md", "references/reliability-testing-deployment.md",
"references/ai-agents.md", "references/ai-built-apps.md", "references/automation-workflows.md",
"references/reverse-engineering.md", "references/source-register.md",
"templates/assessment.md", "templates/threat-model.md", "templates/source-audit.md",
"templates/signoff-checklist.md", "references/test-catalogue.md",
"references/tests-core.md", "references/tests-security.md",
"references/tests-performance-reliability.md", "references/tests-infrastructure-operations.md",
"references/tests-ux-accessibility.md", "references/tests-data.md", "references/tests-ai-agents.md",
"references/tests-cost-architecture.md", "references/tests-reverse-engineering.md",
"references/tests-governance-release.md", "scripts/build_signoff.py",
"scripts/package_skill.py", "evals/cases.jsonl", "evals/rubric.md", "evals/results.md"]
LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")

def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]).resolve()
    errors = [f"missing file: {p}" for p in REQUIRED if not (root / p).is_file()]
    skill = root / "SKILL.md"
    if skill.is_file():
        text = skill.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            errors.append("SKILL.md lacks YAML frontmatter")
        else:
            front = text.split("---", 2)[1]
            name = re.search(r"(?m)^name:\s*([a-z0-9-]+)\s*$", front)
            desc = re.search(r"(?m)^description:\s*\S", front)
            if not name or name.group(1) != root.name:
                errors.append("skill name must match folder name")
            if not desc:
                errors.append("skill description missing")
            # Agent Skills spec limits: name 1-64 chars, no leading/trailing/double
            # hyphens; description 1-1024 chars; no XML tags in either.
            if name and (len(name.group(1)) > 64 or name.group(1).startswith("-")
                         or name.group(1).endswith("-") or "--" in name.group(1)):
                errors.append("skill name breaks spec (<=64 chars, no edge/double hyphens)")
            desc_line = re.search(r"(?m)^description:\s*(.+)$", front)
            if desc_line and len(desc_line.group(1).strip()) > 1024:
                errors.append("skill description exceeds 1024 characters")
            if re.search(r"<[A-Za-z/][^>]*>", front):
                errors.append("frontmatter must not contain XML tags")
            if len(text.splitlines()) > 500:
                errors.append("SKILL.md exceeds 500 lines; move detail to references/")
    ui = root / "agents/openai.yaml"
    if ui.is_file():
        body = ui.read_text(encoding="utf-8")
        for key in ("display_name:", "short_description:", "default_prompt:", "$uecs"):
            if key not in body:
                errors.append(f"openai.yaml missing {key}")
    for md in root.rglob("*.md"):
        body = md.read_text(encoding="utf-8")
        for target in LINK_RE.findall(body):
            target = target.split("#", 1)[0]
            if target.startswith(("https://", "http://", "mailto:")) or not target:
                continue
            if not (md.parent / target).exists():
                errors.append(f"broken link: {md.relative_to(root)} -> {target}")
    reg = root / "references/source-register.md"
    if reg.is_file():
        body = reg.read_text(encoding="utf-8")
        if "Audit date" not in body or "Version/date" not in body:
            errors.append("source register missing audit date/version")
        if body.count("| OAI-") < 5 or body.count("| RE-") < 6:
            errors.append("source register coverage incomplete")
    cases = []
    path = root / "evals/cases.jsonl"
    if path.is_file():
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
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
    # Test catalogue: unique IDs, valid Required values, all 74 original tests,
    # and a sign-off checklist generated from the current tables.
    catalogue_ok = (root / "scripts/build_signoff.py").is_file()
    if catalogue_ok:
        sys.dont_write_bytecode = True
        sys.path.insert(0, str(root / "scripts"))
        import build_signoff
        cat_errors = build_signoff.problems(root)
        errors.extend(cat_errors)
        tests = sum(len(t) for _, _, t in build_signoff.parse(root)) if not cat_errors else 0
    if errors:
        print("UECS validation: FAIL")
        print("\n".join("- " + e for e in errors))
        return 1
    print(f"UECS validation: PASS ({len(REQUIRED)} files, local links, source register, "
          f"{tests} catalogue tests in sync with sign-off, {len(cases)} eval cases)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

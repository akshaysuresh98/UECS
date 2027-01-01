"""Shared parts of the audit_*.py scripts: walking files, reading CI commands, and the report.

The audited folder is read as data. Nothing in it is imported or run.
"""
import argparse
import json
import re
import sys
import traceback
from pathlib import Path

SKIP_DIRS = {".git", ".hg", "node_modules", ".venv", "venv", "env", "site-packages", "__pycache__", ".tox", ".nox",
             ".next", ".nuxt", "dist", "build", "vendor", ".mypy_cache", ".pytest_cache", ".ruff_cache", "coverage"}
MAX_BYTES = 2_000_000
ACCEPTED = re.compile(r"uecs-ok:\s*\S+")


class AuditError(Exception):
    """The check could not run. Exit code 2, never a pass."""


class Report:
    """level "fail" is a certain fault and sets exit code 1. level "check" is a lead for a person."""

    def __init__(self, script, root):
        self.script, self.root = script, root
        self.findings, self.checked, self.not_checked, self.accepted = [], [], [], 0

    def add(self, rule, level, test, message, file="", line=0):
        self.findings.append({"rule": rule, "level": level, "test": test, "file": file, "line": line, "message": message})

    def skip(self, note):
        if note not in self.not_checked:
            self.not_checked.append(note)

    def count(self, number, what):
        """Say how much was read, so that an empty run is not taken for a clean one."""
        self.checked.append(f"{number} {what}")

    def data(self):
        order = {"fail": 0, "check": 1}
        findings = sorted(self.findings, key=lambda f: (order[f["level"]], f["file"], f["line"], f["rule"], f["message"]))
        return {"script": self.script, "root": str(self.root), "findings": findings,
                "result": "FAIL" if any(f["level"] == "fail" for f in findings) else "PASS",
                "accepted": self.accepted, "checked": self.checked, "not_checked": self.not_checked}

    def markdown(self):
        data = self.data()
        fails = sum(f["level"] == "fail" for f in data["findings"])
        leads = len(data["findings"]) - fails
        out = [f"# {self.script}: {data['result']}", "",
               f"{fails} certain fault(s), {leads} lead(s) for a person to check, {self.accepted} accepted with a reason."]
        if self.checked:
            out.append(f"Read: {', '.join(self.checked)}.")
        out.append("")
        if data["findings"]:
            out += ["| Level | Where | What | Test |", "|---|---|---|---|"]
            rows = {}  # the same finding on many lines of a file takes one row
            for f in data["findings"]:
                rows.setdefault((f["level"], f["file"], f["message"], f["test"]), []).append(f["line"])
            for (level, file, message, test), lines in rows.items():
                where = f"{file}:{', '.join(map(str, lines))}" if any(lines) else file
                message = message.replace("|", "\\|").replace("\n", " ")
                out.append(f"| {level.upper()} | {where} | {message} | {test} |")
            out.append("")
        if self.not_checked:
            out += ["Not checked:", "", *(f"- {note}" for note in self.not_checked), ""]
        if not fails:
            out.append("A pass covers only the rules in this script. It is not a review.")
        return "\n".join(out)


def main(script, description, audit, options=()):
    """Parse arguments, run audit(root, args, report), print, and return the exit code."""
    parser = argparse.ArgumentParser(prog=script, description=description)
    parser.add_argument("root", type=Path, nargs="?", default=Path("."), help="folder to audit (default: here)")
    parser.add_argument("--json", metavar="FILE", help="also write the report as JSON; - prints it instead of the summary")
    for flags, settings in options:
        parser.add_argument(*flags, **settings)
    args = parser.parse_args()
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    root = args.root.resolve()
    report = Report(script, root)
    try:
        if not root.is_dir():
            raise AuditError(f"no such folder: {args.root}")
        audit(root, args, report)
    except AuditError as exc:
        print(f"{script}: could not check: {exc}", file=sys.stderr)
        return 2
    except Exception:  # a crash must never look like a finding (1) or a pass (0)
        traceback.print_exc()
        print(f"{script}: could not check: the script itself failed", file=sys.stderr)
        return 2
    data = report.data()
    text = json.dumps(data, indent=2, ensure_ascii=False)
    if args.json == "-":
        print(text)
    else:
        if args.json:
            Path(args.json).write_text(text + "\n", encoding="utf-8")
        print(report.markdown())
    return 1 if data["result"] == "FAIL" else 0


def walk(root, suffixes=None, names=()):
    """Yield (path, relative name) for files below root, without links and installed packages."""
    stack = [root]
    while stack:
        folder = stack.pop()
        for path in sorted(folder.iterdir(), reverse=True):
            if path.is_symlink():
                continue
            if path.is_dir():
                if path.name not in SKIP_DIRS:
                    stack.append(path)
            elif suffixes is None or path.suffix.lower() in suffixes or path.name in names:
                yield path, path.relative_to(root).as_posix()


def read_text(path, report=None, rel=""):
    """Text of a file, or None (and a note) when it is too big or not text."""
    data = path.read_bytes()
    if len(data) > MAX_BYTES or b"\0" in data[:4096]:
        if report:
            report.skip(f"{rel}: too large or not text")
        return None
    return data.decode("utf-8", errors="replace").replace("\r\n", "\n").lstrip("\ufeff")


def is_test_path(rel):
    parts = rel.lower().split("/")
    return any(p in {"test", "tests", "__tests__", "spec", "e2e", "fixtures", "testdata"} for p in parts[:-1]) or \
        bool(re.search(r"(^test_|_test\.|\.test\.|\.spec\.|^conftest\.)", parts[-1]))


def is_fixture_path(rel):
    return any(p in {"fixtures", "testdata", "__fixtures__"} for p in rel.lower().split("/")[:-1])


def load_json(path, what):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise AuditError(f"{what} {path} cannot be read: {exc}") from exc
    if not isinstance(data, dict):
        raise AuditError(f"{what} {path} must hold a JSON object")
    return data


def workflow_files(root):
    """GitHub workflows and local actions."""
    found = sorted((root / ".github" / "workflows").glob("*.y*ml")) if (root / ".github" / "workflows").is_dir() else []
    found += [p for p, _ in walk(root, set(), ("action.yml", "action.yaml"))]
    return [(p, p.relative_to(root).as_posix()) for p in found if not p.is_symlink()]


def without_comments(text):
    """Blank whole-line comments, so line numbers stay right."""
    return "\n".join("" if line.lstrip().startswith("#") else line for line in text.split("\n"))


def joined(lines):
    """Join lines that end in a backslash. Yield (number of the first line, text)."""
    start, buffer = 0, ""
    for number, line in lines:
        if not buffer:
            start = number
        if line.rstrip().endswith("\\"):
            buffer += line.rstrip()[:-1] + " "
            continue
        yield start, buffer + line
        buffer = ""
    if buffer:
        yield start, buffer


def run_commands(text):
    """Yield (line number, command) for each `run:` step of a workflow. Reads the usual layouts, not all of YAML.

    Shell comments stay in: GitHub fills in ${{ }} before the shell sees them.
    """
    lines = text.split("\n")
    i = 0
    while i < len(lines):
        match = re.match(r"^(\s*(?:-\s+)?)run:\s*(.*)$", lines[i])
        if not match:
            i += 1
            continue
        indent, rest = len(match.group(1)), match.group(2).strip()
        if re.fullmatch(r"[|>][+-]?\d*[+-]?", rest):
            block, i = [], i + 1
            while i < len(lines) and (not lines[i].strip() or len(lines[i]) - len(lines[i].lstrip()) > indent):
                block.append((i + 1, lines[i].strip()))
                i += 1
            block = [b for b in block if b[1]]
            if rest.startswith(">") and block:
                yield block[0][0], " ".join(b[1] for b in block)
            else:
                yield from joined(block)
        else:
            if len(rest) > 1 and rest[0] == rest[-1] and rest[0] in "'\"":
                rest = rest[1:-1]
            yield i + 1, rest
            i += 1


def dockerfiles(root):
    for path, rel in walk(root):
        name = path.name.lower()
        if name in {"dockerfile", "containerfile"} or name.startswith("dockerfile.") or name.endswith(".dockerfile"):
            yield path, rel


def docker_instructions(text):
    """Yield (line number, instruction in capitals, arguments)."""
    lines = [(n, line) for n, line in enumerate(text.split("\n"), 1) if line.strip() and not line.lstrip().startswith("#")]
    for number, line in joined(lines):
        match = re.match(r"\s*([A-Za-z]+)\s+(.+)", line)
        if match:
            yield number, match.group(1).upper(), match.group(2).strip()


def docker_bases(text):
    """Yield (line number, base image) for each FROM that names an outside image."""
    stages = set()
    for number, word, rest in docker_instructions(text):
        if word != "FROM":
            continue
        parts = [p for p in rest.split() if not p.startswith("--")]
        if parts and parts[0].lower() not in stages and parts[0].lower() != "scratch":
            yield number, parts[0]
        if len(parts) >= 3 and parts[1].lower() == "as":
            stages.add(parts[2].lower())

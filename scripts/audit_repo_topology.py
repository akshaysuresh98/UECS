#!/usr/bin/env python3
"""Look at a git repository's branches, package copies, data files, and test setup (OPS-25, OPS-26, CORE-26).

Usage: python3 scripts/audit_repo_topology.py [folder] [--reviewed FILE] [--json FILE]
Exit code: 0 no certain fault, 1 certain fault, 2 could not check.

--reviewed names a JSON file that lists data files somebody opened and checked:
  {"files": [{"path": "seed.db", "sha256": "...", "note": "made-up rows, checked by Sam"}]}
"""
import configparser
import hashlib
import json
import os
import re
import subprocess
import sys
import tomllib
from collections import defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
import audit_common as common  # noqa: E402

DATA_FILE = re.compile(r"\.(db3?|sqlite3?|duckdb|mdb|dump|bak|zip|7z|rar|tar|tgz|tbz2|txz|gz|bz2|xz)$", re.I)
PACKAGED = re.compile(r"\.(whl|egg|jar|war|nupkg|gem|crate)$", re.I)
TABLE_FILE = re.compile(r"\.(csv|tsv|xlsx?|parquet)$", re.I)
SQLITE = b"SQLite format 3\0"
NOT_PACKAGES = {"tests", "test", "docs", "examples", "migrations", "versions", "fixtures", "scripts", "e2e"}
RUNNER = re.compile(r"\b(pytest|py\.test|unittest|vitest|jest|mocha|tox|nox|(?:npm|pnpm|yarn)(?: run)? test|go test|cargo test)\b")
LEFT_OUT = re.compile(r"--ignore(?:-glob)?[= ]\S+|--deselect[= ]\S+|-[km][= ]?[\"']?[^\"']*\bnot\b[^\"']*[\"']?"
                      r"|--exclude[= ]\S+|--testPathIgnorePatterns[= ]\S+")
FILTERED = re.compile(r"\|\s*(grep\s+-\w*v\w*\s+(?:'[^']*'|\"[^\"]*\"|[^\s|)]+))")  # a list of test files with some taken out
OPTIONS = [(["--reviewed"], {"metavar": "FILE", "type": Path, "help": "JSON list of data files somebody opened and checked"})]


def git(root, *args, ok=(0,)):
    """Run git without the programs that the repository's own settings could name."""
    env = {**os.environ, "GIT_OPTIONAL_LOCKS": "0", "GIT_TERMINAL_PROMPT": "0", "LC_ALL": "C"}
    try:
        done = subprocess.run(["git", "-c", "core.fsmonitor=false", "-c", "core.quotePath=false", "-C", str(root), *args],
                              capture_output=True, env=env, timeout=300)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise common.AuditError(f"git did not run: {exc}") from exc
    if done.returncode not in ok:
        raise common.AuditError(f"git {args[0]}: {done.stderr.decode('utf-8', 'replace').strip()[:300]}")
    return done.returncode, done.stdout.decode("utf-8", "replace")


def check_branches(root, report):
    if git(root, "rev-parse", "--is-shallow-repository")[1].strip() == "true":
        report.skip("Branch history: this is a shallow clone. Run git fetch --unshallow first")
        return
    refs = {}
    for line in git(root, "for-each-ref", "--format=%(refname)%09%(objectname)%09%(symref)", "refs/heads", "refs/remotes")[1].splitlines():
        name, commit, symbolic = line.split("\t")
        if not symbolic:
            refs[name] = commit
    main = git(root, "symbolic-ref", "-q", "refs/remotes/origin/HEAD", ok=(0, 1))[1].strip()
    if main not in refs:
        main = next((r for r in ("refs/heads/main", "refs/remotes/origin/main", "refs/heads/master",
                                 "refs/remotes/origin/master") if r in refs), "")
    if not main:
        report.skip("Branch history: no main branch found to compare with")
        return
    for name, commit in sorted(refs.items()):
        if name != main and git(root, "merge-base", refs[main], commit, ok=(0, 1))[0] == 1:
            short = re.sub(r"^refs/(heads|remotes)/", "", name)
            pages = short.split("/")[-1] in {"gh-pages", "pages"}
            report.add("orphan-branch", "check" if pages else "fail", "OPS-25",
                       f"{short} shares no history with {main.split('/')[-1]}, so it cannot be merged normally")


def check_packages(files, root, report):
    """files maps each tracked path to its blob hash."""
    homes = defaultdict(list)
    folders = {path.rsplit("/", 1)[0] for path in files if path.endswith("/__init__.py")}
    for folder in sorted(folders):
        parent, _, name = folder.rpartition("/")
        if parent not in folders and name.lower() not in NOT_PACKAGES and not common.is_fixture_path(folder + "/x"):
            homes[name].append(folder)
    for name, places in homes.items():
        if len(places) < 2:
            continue
        contents = [{blob for path, (blob, size) in files.items() if path.startswith(place + "/") and size} for place in places]
        smallest = min(len(c) for c in contents)
        shared = max(len(a & b) for i, a in enumerate(contents) for b in contents[i + 1:])
        copy = smallest > 0 and shared * 2 >= smallest
        report.add("duplicate-package", "fail" if copy else "check", "OPS-25",
                   f"Package {name} exists at {', '.join(places)}" + (" with the same files. Keep one" if copy else ". Confirm which one is used"),
                   places[0])
    names = defaultdict(list)
    for path in files:
        if path.split("/")[-1] == "package.json" and not common.is_fixture_path(path):
            try:
                name = json.loads((root / path).read_text(encoding="utf-8")).get("name")
            except (OSError, ValueError, AttributeError):
                report.skip(f"{path}: not readable as JSON")
                continue
            if name:
                names[name].append(path)
    for name, places in names.items():
        if len(places) > 1:
            report.add("duplicate-package", "check", "OPS-25",
                       f"Node package {name} is declared in {', '.join(sorted(places))}. Confirm which one is used", sorted(places)[0])


def load_reviewed(path):
    if not path:
        return {}
    entries = common.load_json(path, "reviewed list").get("files", [])
    for entry in entries:
        if not all(str(entry.get(key, "")).strip() for key in ("path", "sha256", "note")):
            raise common.AuditError(f"each reviewed file needs a path, a sha256, and a note: {entry}")
    return {e["path"]: e["sha256"].lower() for e in entries}


def check_data_files(files, root, reviewed, report):
    for path, (_, size) in sorted(files.items()):
        full = root / path
        if common.is_fixture_path(path) or full.is_symlink() or not full.is_file():
            continue
        with full.open("rb") as handle:
            database = handle.read(16) == SQLITE
        if not (database or DATA_FILE.search(path) or PACKAGED.search(path) or TABLE_FILE.search(path)):
            continue
        note = ""
        if path in reviewed:
            if hashlib.sha256(full.read_bytes()).hexdigest() == reviewed[path]:
                report.accepted += 1
                continue
            note = " It changed since somebody reviewed it."
        sure = database or DATA_FILE.search(path)
        advice = "Confirm where it came from, and compare its hash with the publisher's" if PACKAGED.search(path) else \
            "Open it offline: secret scanners read text and skip what is inside"
        report.add("tracked-data-file", "fail" if sure else "check", "OPS-26",
                   f"{'Database' if database else 'Packaged code' if PACKAGED.search(path) else 'Data file or archive'} in version control, {size} bytes.{note} {advice}", path)
    past = git(root, "log", "--all", "--diff-filter=A", "--name-only", "--format=")[1]
    for path in sorted({p for p in past.splitlines() if DATA_FILE.search(p)} - set(files)):
        if not common.is_fixture_path(path):
            report.add("data-file-in-history", "check", "OPS-26",
                       "Removed from the current files but still in history, where anyone with a clone can read it", path)


def test_settings(root, report):
    """Yield (file, line, options) for test options kept in settings files."""
    path = root / "pyproject.toml"
    if path.is_file():
        try:
            tool = tomllib.loads(path.read_text(encoding="utf-8")).get("tool", {})
            options = tool.get("pytest", {}).get("ini_options", {}).get("addopts", "")
            yield "pyproject.toml", 0, " ".join(options) if isinstance(options, list) else options
        except (tomllib.TOMLDecodeError, UnicodeDecodeError, AttributeError) as exc:
            report.skip(f"pyproject.toml: {exc}")
    for name, section in (("pytest.ini", "pytest"), ("tox.ini", "pytest"), ("setup.cfg", "tool:pytest")):
        path = root / name
        if path.is_file():
            parser = configparser.ConfigParser(interpolation=None, strict=False)
            try:
                parser.read_string(path.read_text(encoding="utf-8"))
                yield name, 0, parser.get(section, "addopts", fallback="")
            except (configparser.Error, UnicodeDecodeError) as exc:
                report.skip(f"{name}: {exc}")


def check_test_setup(root, workflows, report):
    commands = [(rel, n, command) for rel, text in workflows for n, command in common.run_commands(text) if RUNNER.search(command)]
    for rel, number, command in commands:
        if re.search(r"\|\|\s*(true|:|exit 0)\b|;\s*(true|exit 0)\s*$", command):
            report.add("tests-cannot-fail", "fail", "CORE-26", f"This test command always succeeds: {command.strip()[:100]}", rel, number)
    lists = [(rel, n, match.group(1)) for rel, text in workflows for n, command in common.run_commands(text)
             for match in FILTERED.finditer(command) if "test" in command[:match.end()].lower()]
    options = [(rel, n, found) for rel, n, text in [*commands, *test_settings(root, report)] for found in LEFT_OUT.findall(text)]
    for rel, number, found in [*options, *lists]:
        report.add("tests-left-out", "check", "CORE-26",
                   f"Tests are left out here: {found.strip()}. Confirm that they run somewhere else", rel, number)


def numbers(text):
    return tuple(int(n) for n in re.findall(r"\d+", text)[:2])


def in_range(version, spec):
    """Whether (major, minor) satisfies a requires-python value. None when the value is not understood."""
    for clause in filter(None, (c.strip() for c in spec.split(","))):
        match = re.fullmatch(r"(>=|<=|==|!=|~=|<|>)\s*(\d+(?:\.\d+)*)(\.\*)?", clause)
        if not match:
            return None
        sign, bound, exact = match.group(1), numbers(match.group(2)), match.group(2).count(".") >= 2
        have = version[:len(bound)]
        if sign == ">=" and have < bound or sign == "<=" and have > bound or sign == "==" and have != bound:
            return False
        if sign == "<" and (have > bound or have == bound and not exact) or sign == ">" and have < bound:
            return False
        if sign == "~=" and (have < bound or version[0] != bound[0]):
            return False
        if sign == "!=" and have == bound and not exact:
            return False
    return True


def check_versions(root, workflows, report):
    for language, image, key in (("Python", r"(?:^|/)python:(\d+\.\d+)", "python"), ("Node", r"(?:^|/)node:(\d+)", "node")):
        shipped = []
        for path, rel in common.dockerfiles(root):
            for number, base in common.docker_bases(common.read_text(path, report, rel) or ""):
                match = re.search(image, base)
                if match:
                    shipped.append((match.group(1), rel, number))
        tested = set()
        for _, text in workflows:
            for value in re.findall(rf"(?m)^\s*(?:-\s+)?{key}(?:-version)?s?:[ \t]*(.*(?:\n\s*-\s*[\"']?\d[\w.]*[\"']?[ \t]*$)*)",
                                    common.without_comments(text)):
                if "${{" not in value:
                    tested.update(re.findall(r"\d+\.\d+" if key == "python" else r"\d+", value))
        spec = ""
        if key == "python" and (root / "pyproject.toml").is_file():
            try:
                spec = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8")).get("project", {}).get("requires-python", "")
            except (tomllib.TOMLDecodeError, UnicodeDecodeError):
                pass
        for version, rel, number in shipped:
            allowed = in_range(numbers(version), spec) if spec else True
            if allowed is None:
                report.skip(f"requires-python {spec} was not understood")
            if allowed is False:
                report.add("version-mismatch", "fail", "GOV-04",
                           f"The image ships {language} {version}, but pyproject.toml asks for {spec}", rel, number)
            elif tested and version not in tested:
                report.add("version-mismatch", "check", "OPS-15",
                           f"The image ships {language} {version}, and CI tests {', '.join(sorted(tested))}", rel, number)


def audit(root, args, report):
    reviewed = load_reviewed(args.reviewed)
    top = git(root, "rev-parse", "--show-toplevel")[1].strip()
    if not os.path.samefile(top, root):
        raise common.AuditError(f"run it on the top folder of the git repository: {top}")
    files = {}
    for entry in filter(None, git(root, "ls-files", "-s", "-z")[1].split("\0")):
        meta, path = entry.split("\t", 1)
        mode, blob, _ = meta.split()
        full = root / path
        if mode.startswith("100"):
            files[path] = (blob, full.stat().st_size if full.is_file() else 0)
    workflows = [(rel, common.read_text(path, report, rel) or "") for path, rel in common.workflow_files(root)]
    check_branches(root, report)
    check_packages(files, root, report)
    check_data_files(files, root, reviewed, report)
    check_test_setup(root, workflows, report)
    check_versions(root, workflows, report)
    report.skip("Whether the live site or published package matches this commit")


if __name__ == "__main__":
    sys.exit(common.main("audit_repo_topology.py", __doc__.splitlines()[0], audit, OPTIONS))

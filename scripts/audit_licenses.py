#!/usr/bin/env python3
"""Check the licence of every package that ships with the product (GOV-03).

Usage: python3 scripts/audit_licenses.py [folder] [--extra NAME] [--site-packages DIR] [--json FILE]
Exit code: 0 all allowed, 1 a licence is not allowed or not known, 2 could not check.

Python licences come from the installed packages, because most Python lockfiles do not record them. The
script reads .venv or venv in the folder, or --site-packages. Node licences come from package-lock.json.

license_exceptions.json in the folder sets the owner's rules. Both keys are optional:
  {"allowed": ["MIT", "Apache-2.0"],
   "exceptions": [{"package": "x", "license": "MPL-2.0", "reason": "used unchanged", "reviewed_by": "Sam"}]}
"""
import json
import re
import sys
import tomllib
from importlib import metadata
from pathlib import Path

sys.dont_write_bytecode = True
import audit_common as common  # noqa: E402

ALLOWED = ["MIT", "MIT-0", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "0BSD", "ISC", "PSF-2.0", "Python-2.0"]
# Names that packages use where an SPDX name should stand.
NAMES = [(r"affero.*(or later|v?3\+)|AGPLv3\+", "AGPL-3.0-or-later"), (r"affero|AGPL", "AGPL-3.0-only"),
         (r"server side public|SSPL", "SSPL-1.0"), (r"lesser general|library or lesser|LGPL", "LGPL"),
         (r"general public|\bGPL", "GPL"), (r"mozilla public.*2|MPL.?2", "MPL-2.0"), (r"eclipse public|EPL", "EPL"),
         (r"^apache|apache software|apache license", "Apache-2.0"), (r"^(the )?mit( license)?$|:: MIT License", "MIT"),
         (r"mit no attribution", "MIT-0"), (r"python software foundation|^psf", "PSF-2.0"), (r"\bISC\b", "ISC"),
         (r"bsd.*(3|new)|(3|new).*bsd", "BSD-3-Clause"), (r"bsd.*(2|simplified)|(2|simplified).*bsd", "BSD-2-Clause"),
         (r"\bbsd\b", "BSD-3-Clause"), (r"unlicense", "Unlicense")]
SPDX = re.compile(r"[A-Za-z0-9][\w.+-]*")


def plain(name):
    return re.sub(r"[-_.]+", "-", name).lower()


def spdx(text):
    """An SPDX expression for a licence text or classifier, or "" when it is not recognised."""
    text = text.strip()
    if not text or text.upper() in {"UNKNOWN", "NOASSERTION", "UNLICENSED"} or text.upper().startswith("SEE LICENSE"):
        return ""
    words = [w for w in SPDX.findall(text) if w not in {"AND", "OR", "WITH"}]
    if re.fullmatch(r"[\w.+()\s-]+", text) and all(re.search(r"\d|^(MIT|ISC|Zlib|Unlicense|curl|X11|NCSA)$", w) for w in words):
        return text
    if len(text) < 200:
        for pattern, name in NAMES:
            if re.search(pattern, text, re.I):
                return name
    return ""


def permitted(expression, allowed):
    """Whether an SPDX expression can be met with allowed licences. OR needs one side, AND needs both."""
    tokens = re.findall(r"\(|\)|[^\s()]+", expression)
    position = 0

    def take():
        nonlocal position
        position += 1
        return tokens[position - 1] if position <= len(tokens) else ""

    def peek():
        return tokens[position].upper() if position < len(tokens) else ""

    def one():
        token = take()
        if token == "(":
            value = either()
            if take() != ")":
                raise ValueError(expression)
            return value
        if not token or token == ")":
            raise ValueError(expression)
        if peek() == "WITH":  # an added permission never makes the base licence stricter
            take(), take()
        return token.lower() in allowed

    def both():
        value = one()
        while peek() == "AND":
            take()
            value = one() and value
        return value

    def either():
        value = both()
        while peek() == "OR":
            take()
            value = both() or value
        return value

    result = either()
    if position != len(tokens):
        raise ValueError(expression)
    return result


def requirement(text, asked=()):
    """(package, extras, condition) of a requirement line, or None for options, links, and extras nobody asked for."""
    text = re.sub(r"\s+#.*", "", text).strip().rstrip("\\")
    match = re.match(r"([A-Za-z0-9][\w.-]*)\s*(?:\[([^\]]*)\])?\s*(?:@|[<>=!~;(]|$)", text)
    if not match:
        return None
    condition = text.partition(";")[2].strip() if "@" not in text else ""
    extra = re.search(r"\bextra\s*==\s*[\"']([^\"']+)", condition)
    if extra and plain(extra.group(1)) not in asked:
        return None
    return plain(match.group(1)), tuple(plain(e) for e in (match.group(2) or "").split(",") if e.strip()), "" if extra else condition


def python_needs(root, extras, report):
    """The declared runtime packages, or None when no Python dependency file exists."""
    needs, found = set(), False
    path = root / "pyproject.toml"
    if path.is_file():
        try:
            data = tomllib.loads(path.read_text(encoding="utf-8"))
        except (tomllib.TOMLDecodeError, UnicodeDecodeError) as exc:
            raise common.AuditError(f"pyproject.toml cannot be read: {exc}") from exc
        if "dependencies" in data.get("project", {}):
            found = True
            needs.update(map(requirement, data["project"]["dependencies"]))
        optional = {plain(n): lines for n, lines in data.get("project", {}).get("optional-dependencies", {}).items()}
        if extras - set(optional):
            raise common.AuditError(f"pyproject.toml has no extra named {', '.join(sorted(extras - set(optional)))}")
        for name, lines in sorted(optional.items()):
            if name in extras:
                found = True
                needs.update(map(requirement, lines))
            else:
                report.skip(f"The optional extra {name}. If the product ships with it, add --extra {name}")
        poetry = data.get("tool", {}).get("poetry", {}).get("dependencies")
        if poetry is not None:
            found = True
            needs.update((plain(n), (), "") for n in poetry if n.lower() != "python")
    pending = [p for p in sorted(root.glob("requirements*")) if p.suffix in {".txt", ".lock", ".in"}
               and not re.search(r"dev|test|doc|lint", p.stem)]
    done = set()
    while pending:
        path = pending.pop()
        if path in done or not path.is_file():
            continue
        done.add(path)
        found = True
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
            more = re.match(r"\s*(?:-r|--requirement)[ =]?\s*(\S+)", line)
            if more:
                target = (path.parent / more.group(1)).resolve()
                if target.is_relative_to(root):
                    pending.append(target)
                else:
                    report.skip(f"{path.name}: {more.group(1)} is outside the folder")
            else:
                needs.add(requirement(line))
    return needs - {None} if found else None


def stated_licence(dist):
    meta = dist.metadata
    choices = [meta.get("License-Expression") or ""]
    classifiers = [c for c in meta.get_all("Classifier") or [] if c.startswith("License ::") and not c.endswith("OSI Approved")]
    names = [spdx(c.split("::")[-1]) or spdx(c) for c in classifiers]
    if names and all(names):
        choices.append(" OR ".join(names) if len(names) > 1 else names[0])
    choices.append(meta.get("License") or "")
    raw = next((c for c in choices if c.strip()), "")
    return next(filter(None, map(spdx, choices)), ""), raw.strip().split("\n")[0][:60]


def python_licences(root, needs, site, report):
    """Yield (package, version, licence, reason) for the declared packages and all they bring in."""
    places = [site] if site else [p for env in (".venv", "venv") for p in
                                  [*(root / env).glob("lib/python*/site-packages"), root / env / "Lib" / "site-packages"] if p.is_dir()]
    if not places:
        report.skip("Installed Python packages: no .venv found. Install the project first, or pass --site-packages")
    installed = {}
    for dist in metadata.distributions(path=[str(p) for p in places]) if places else []:
        if dist.metadata and dist.metadata.get("Name"):
            installed.setdefault(plain(dist.metadata["Name"]), dist)
    pending, done, named = sorted(needs), set(), set()
    while pending:
        name, extras, condition = need = pending.pop()
        if need in done:
            continue
        done.add(need)
        dist = installed.get(name)
        if dist is None:
            if condition:
                report.skip(f"{name}: only needed when {condition}, and not installed here")
            elif name not in named:
                named.add(name)
                yield name, "", "", "not installed here, so its licence cannot be read"
            continue
        pending += filter(None, (requirement(r, extras) for r in dist.requires or []))
        if name in named:
            continue
        named.add(name)
        licence, raw = stated_licence(dist)
        yield name, dist.version, licence, f"states \"{raw}\", which is not a known name" if raw else "states no licence"


def node_licences(path):
    data = common.load_json(path, "lockfile")
    if "packages" not in data:
        raise common.AuditError("package-lock.json is older than version 2 and records no licences. Run npm install with a current npm")
    for place, entry in sorted(data["packages"].items()):
        if "node_modules/" not in place or entry.get("dev") or entry.get("devOptional") or entry.get("link"):
            continue
        stated = entry.get("license", "")
        if isinstance(stated, dict):
            stated = stated.get("type", "")
        yield place.rsplit("node_modules/", 1)[1], entry.get("version", ""), spdx(str(stated)), \
            f"states \"{stated}\", which is not a known name" if stated else "states no licence"


def load_rules(root):
    path = root / "license_exceptions.json"
    if not path.is_file():
        return {a.lower() for a in ALLOWED}, {}
    data = common.load_json(path, "rules")
    exceptions = {}
    for entry in data.get("exceptions", []):
        if not all(str(entry.get(key, "")).strip() for key in ("package", "license", "reason", "reviewed_by")):
            raise common.AuditError(f"each licence exception needs a package, license, reason, and reviewed_by: {json.dumps(entry)}")
        exceptions[plain(entry["package"])] = entry["license"].strip().lower()
    return {a.lower() for a in data.get("allowed", ALLOWED)}, exceptions


def audit(root, args, report):
    allowed, exceptions = load_rules(root)
    needs = python_needs(root, set(map(plain, args.extra)), report)
    lock = root / "package-lock.json"
    if needs is None and not lock.is_file():
        raise common.AuditError("no Python or npm dependency file found at the top of the folder")
    packages = [("Python", *p) for p in python_licences(root, needs, args.site_packages, report)] if needs is not None else []
    packages += [("npm", *p) for p in node_licences(lock)] if lock.is_file() else []
    report.count(len(packages), "package(s)")
    for kind, name, version, licence, reason in packages:
        excepted = exceptions.get(plain(name))
        label = f"{name} {version}".strip()
        if excepted is not None and excepted == (licence.lower() or "unknown"):
            report.accepted += 1
        elif not licence:
            report.add("licence-unknown", "fail", "GOV-03", f"{label} ({kind}): {reason}")
        else:
            try:
                good = permitted(licence, allowed)
            except ValueError:
                good = False
            if not good:
                report.add("licence-not-allowed", "fail", "GOV-03", f"{label} ({kind}) is under {licence}, which is not on the allowed list")
    report.skip("Copied code, fonts, images, and data, and the terms of hosted services")
    report.skip("Other lockfiles (yarn, pnpm, bun) and packages below the top folder")


if __name__ == "__main__":
    sys.exit(common.main("audit_licenses.py", __doc__.splitlines()[0], audit,
                         [(["--extra"], {"metavar": "NAME", "action": "append", "default": [], "help": "also read this optional extra"}),
                          (["--site-packages"], {"metavar": "DIR", "type": Path, "help": "where the project's packages are installed"})]))

#!/usr/bin/env python3
"""Look for weak spots in GitHub workflows and Dockerfiles (SEC-09, SEC-31, SEC-32).

Usage: python3 scripts/audit_ci_supply_chain.py [folder] [--json FILE]
Exit code: 0 no certain fault, 1 certain fault, 2 could not check.

It reads the usual YAML layouts line by line, because the standard library has no YAML parser.
"""
import re
import sys

sys.dont_write_bytecode = True
import audit_common as common  # noqa: E402

PINNED = re.compile(r"@[0-9a-f]{40}$")
DIGEST = re.compile(r"@sha256:[0-9a-f]{64}$")
PRIVILEGED = re.compile(r"(?m)^[ \t]*(?:-\s*)?[\"']?(pull_request_target|workflow_run)[\"']?\s*:?|^on:.*\b(pull_request_target|workflow_run)\b")
PR_CODE = re.compile(r"(?m)^[ \t]*(?:ref|repository):.*(github\.event\.(pull_request|workflow_run)\.head|github\.head_ref|refs/pull/)"
                     r"|allow-unsafe-pr-checkout:\s*[\"']?true")
OUTSIDE_TEXT = re.compile(r"\$\{\{[^}]*\b(github\.head_ref|github\.event\.(?:issue|pull_request|comment|review|review_comment|discussion"
                          r"|head_commit|workflow_run|pages|commits)[\w.\[\]*]*\.(?:title|body|message|name|email|ref|label|head_branch|page_name))\b")


def check_workflow(rel, text, report):
    lines = text.split("\n")
    for number, line in enumerate(lines, 1):
        used = re.match(r"\s*(?:-\s+)?uses:\s*[\"']?([^\"'\s#]+)", line)
        if used and not used.group(1).startswith("./"):
            target = used.group(1)
            if not (DIGEST if target.startswith("docker://") else PINNED).search(target):
                report.add("unpinned-action", "fail", "SEC-09",
                           f"{target} can change without you seeing it. Pin it to a full commit SHA or image digest", rel, number)
    if not rel.startswith(".github/workflows/"):
        for number, command in common.run_commands(text):
            check_command(rel, number, command, report)
        return
    privileged = PRIVILEGED.search(text)
    if privileged:
        name = privileged.group(1) or privileged.group(2)
        code = PR_CODE.search(text)
        if code:
            number = text[:code.start()].count("\n") + 1
            report.add("outside-code-with-rights", "fail", "SEC-31",
                       f"{name} runs with the repository's rights and this step fetches code from the pull request", rel, number)
        else:
            number = text[:privileged.start()].count("\n") + 1
            report.add("outside-code-with-rights", "check", "SEC-31",
                       f"{name} runs with the repository's rights. Confirm that no outside code or text reaches a command", rel, number)
    write_all = next((n for n, line in enumerate(lines, 1) if re.match(r"\s*permissions:\s*write-all", line)), 0)
    if write_all:
        report.add("token-rights", "fail", "SEC-31", "The token may write to everything. Grant only what each job needs", rel, write_all)
    elif not re.search(r"(?m)^\s*permissions:", text):
        report.add("token-rights", "check", "SEC-31", "No permissions line, so the token gets the repository's default rights", rel)
    if re.search(r"(?m)^\s*secrets:\s*inherit", text):
        report.add("printed-secret", "check", "SEC-31", "Every secret is handed to the called workflow (secrets: inherit)", rel)
    for number, command in common.run_commands(text):
        check_command(rel, number, command, report)


def check_command(rel, number, command, report):
    outside = OUTSIDE_TEXT.search(command)
    if outside:
        report.add("outside-text-in-command", "fail", "SEC-31",
                   f"{outside.group(1)} is written by outsiders and becomes part of the command. Pass it through env", rel, number)
    if re.search(r"\b(echo|printf|cat)\b[^|>]*\$\{\{\s*secrets\.", command) and "|" not in command:
        report.add("printed-secret", "check", "SEC-08", "A secret is printed. Masking can fail when the value is changed or split", rel, number)
    check_install(rel, number, command, report)


def check_install(rel, number, command, report):
    for part in re.split(r"&&|;|\|\|", command):
        pip = re.search(r"\b(?:pip3?|uv pip)\s+install\s+(.*)", part)
        if pip and "--require-hashes" not in part:
            own = [a for a in pip.group(1).split() if not a.startswith("-")]
            if any(not re.match(r"\.(\[.*\])?$|\.?/", a.strip("'\"")) for a in own):
                report.add("unhashed-install", "check", "SEC-09", f"Installs without checking hashes: {part.strip()[:80]}", rel, number)
            elif own and "--no-deps" not in part:
                report.add("unhashed-install", "check", "SEC-09",
                           f"Brings in the project's own packages without checking hashes: {part.strip()[:80]}. "
                           "Install a hashed list first, then add --no-deps", rel, number)
        if re.search(r"\bnpm\s+(install|i)\s*(-(?!g)[\w-]+\s*)*$", part.strip()):
            report.add("unhashed-install", "check", "SEC-09",
                       f"{part.strip()[:80]} may change the lockfile. Use npm ci", rel, number)


def check_dockerfile(rel, text, report):
    for number, image in common.docker_bases(text):
        if "$" in image:
            report.add("unpinned-image", "check", "SEC-09", f"The base image comes from a variable: {image}", rel, number)
        elif not DIGEST.search(image):
            report.add("unpinned-image", "fail", "SEC-09", f"{image} can change without you seeing it. Add its @sha256 digest", rel, number)
    user, stage, stages = None, None, {}
    for number, word, rest in common.docker_instructions(text):
        if word == "FROM":
            parts = [p.lower() for p in rest.split() if not p.startswith("--")]
            user = stages.get(parts[0]) if parts else None
            stage = parts[2] if len(parts) >= 3 and parts[1] == "as" else None
        elif word == "USER":
            user = (number, rest.split(":")[0].strip())
        elif word == "RUN":
            check_install(rel, number, rest, report)
        if stage:
            stages[stage] = user
    if user is None:
        report.add("root-container", "check", "SEC-32", "The last stage names no USER, so it runs as the base image's user, often root", rel)
    elif user[1] in {"root", "0"}:
        report.add("root-container", "fail", "SEC-32", "The container runs as root", rel, user[0])


def audit(root, args, report):
    checked = 0
    for path, rel in common.workflow_files(root):
        text = common.read_text(path, report, rel)
        if text is not None:
            check_workflow(rel, text, report)
            checked += 1
    for path, rel in common.dockerfiles(root):
        text = common.read_text(path, report, rel)
        if text is not None:
            check_dockerfile(rel, text, report)
            checked += 1
    if not checked:
        raise common.AuditError("no GitHub workflow or Dockerfile found")
    report.count(checked, "workflow or Docker file(s)")
    report.skip("Repository settings such as branch protection, secret scopes, and who can publish")


if __name__ == "__main__":
    sys.exit(common.main("audit_ci_supply_chain.py", __doc__.splitlines()[0], audit))

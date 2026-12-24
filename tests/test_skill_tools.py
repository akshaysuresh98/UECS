"""Tests for the UECS scripts. Standard library only: python -m unittest discover -s tests"""
import http.server
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest
import zipfile
from datetime import date, timedelta
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
NOT_SHIPPED = ["README.md", "SECURITY.md"]
PARTS = ["SKILL.md", "UECS-STANDARD.md", "LICENSE", "agents", "references", "templates", "evals", "scripts", *NOT_SHIPPED]


class SkillCopy(unittest.TestCase):
    """Each test works on its own throwaway copy, never on the repository."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.root = self.copy_to("uecs")

    def copy_to(self, folder):
        root = self.tmp / folder
        root.mkdir(parents=True)
        for part in PARTS:
            src = REPO / part
            if src.is_dir():
                shutil.copytree(src, root / part, ignore=shutil.ignore_patterns("__pycache__"))
            else:
                shutil.copy2(src, root / part)
        return root

    def run_script(self, name, *args, root=None):
        root = root or self.root
        return subprocess.run([sys.executable, str(root / "scripts" / name), *map(str, args)],
                              cwd=root, capture_output=True, text=True, encoding="utf-8", timeout=60)

    def edit(self, rel, pattern, replacement):
        path = self.root / rel
        text, n = re.subn(pattern, replacement, path.read_text(encoding="utf-8"), count=1)
        self.assertEqual(n, 1, f"test setup: {pattern!r} not found in {rel}")
        path.write_text(text, encoding="utf-8", newline="\n")

    def rebuild(self):
        self.assertEqual(self.run_script("build_signoff.py").returncode, 0)

    def assert_reported(self, *words):
        result = self.run_script("validate_skill.py", ".")
        self.assertEqual(result.returncode, 1, "validator passed: " + result.stdout)
        for word in words:
            self.assertIn(word, result.stdout)


class ValidatorTests(SkillCopy):
    def test_current_skill_passes(self):
        result = self.run_script("validate_skill.py", ".")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_git_clone_with_the_repository_name_passes(self):
        clone = self.copy_to("clone/UECS")
        (clone / ".git").mkdir()
        result = self.run_script("validate_skill.py", ".", root=clone)
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_installed_copy_in_a_wrong_folder_fails(self):
        other = self.copy_to("installed/my-checks")
        result = self.run_script("validate_skill.py", ".", root=other)
        self.assertEqual(result.returncode, 1)
        self.assertIn("folder", result.stdout)

    def test_never_runs_code_from_the_folder_it_checks(self):
        target = self.copy_to("downloaded/uecs")
        marker = self.tmp / "ran.txt"
        (target / "scripts" / "build_signoff.py").write_text(
            f"open({str(marker)!r}, 'w').close()\ndef problems(root): return []\ndef parse(root): return []\n",
            encoding="utf-8")
        self.run_script("validate_skill.py", target)
        self.assertFalse(marker.exists(), "code from the checked folder was executed")

    def test_missing_licence_is_reported(self):
        (self.root / "LICENSE").unlink()
        self.assert_reported("missing file: LICENSE")

    def test_broken_heading_link_is_reported(self):
        self.edit("references/ai-built-apps.md", r"#sec-12-rate-limiting", "#no-such-heading")
        self.assert_reported("no-such-heading")

    def test_link_that_leaves_the_skill_folder_is_reported(self):
        (self.tmp / "outside.md").write_text("x", encoding="utf-8")
        self.edit("references/security.md", r"\n\n", "\n\n[x](../../outside.md)\n\n")
        self.assert_reported("outside.md")

    def test_wrong_total_is_reported_in_every_document_that_states_it(self):
        for doc in ("README.md", "SKILL.md", "UECS-STANDARD.md"):
            with self.subTest(doc):
                before = (self.root / doc).read_text(encoding="utf-8")
                self.edit(doc, r"\b\d{3}( named)? tests\b", "999 tests")
                self.assert_reported(doc, "999")
                (self.root / doc).write_text(before, encoding="utf-8", newline="\n")

    def test_wrong_category_count_is_reported(self):
        for doc in ("README.md", "UECS-STANDARD.md"):
            with self.subTest(doc):
                before = (self.root / doc).read_text(encoding="utf-8")
                self.edit(doc, r"(?m)^\| 2 \| Security \| \d+", "| 2 | Security | 99")
                self.assert_reported(doc, "Security")
                (self.root / doc).write_text(before, encoding="utf-8", newline="\n")

    def test_wrong_number_of_added_tests_is_reported(self):
        self.edit("README.md", r"\b\d+ were added\b", "99 were added")
        self.assert_reported("README.md says 99 added tests")

    def test_wrong_split_of_original_and_added_tests_is_reported(self):
        self.edit("UECS-STANDARD.md", r"\| Security \| (\d+) \(10 \+ \d+\)", r"| Security | \1 (11 + 30)")
        self.assert_reported("original tests under Security", "added tests under Security")

    def test_wrong_id_range_in_the_catalogue_is_reported(self):
        self.edit("references/test-catalogue.md", r"SEC-01 to SEC-\d\d", "SEC-01 to SEC-99")
        self.assert_reported("test-catalogue.md", "SEC")

    def test_version_mismatch_is_reported(self):
        self.edit("SKILL.md", r'version: "[\d.]+"', 'version: "9.9"')
        self.assert_reported("version", "9.9")

    def test_wrong_number_of_eval_cases_in_readme_is_reported(self):
        self.edit("README.md", r"\(\d+ cases", "(3 cases")
        self.assert_reported("README.md", "cases")

    def test_reference_to_a_test_that_does_not_exist_is_reported(self):
        self.edit("references/security.md", r"\n\n", "\n\nSee SEC-98.\n\n")
        self.assert_reported("SEC-98")

    def test_source_without_a_link_is_reported(self):
        self.edit("references/source-register.md", r"(?m)^(\| OAI-01 \| )\[([^\]]+)\]\([^)]+\)", r"\1\2")
        self.assert_reported("OAI-01")

    def test_source_id_used_twice_is_reported(self):
        self.edit("references/source-register.md", r"(?m)^\| OAI-02 \|", "| OAI-01 |")
        self.assert_reported("OAI-01 is used twice")

    def test_source_id_that_is_also_a_test_id_is_reported(self):
        self.edit("references/source-register.md", r"(?m)^\| OAI-01 \|", "| SEC-01 |")
        self.assert_reported("SEC-01")


class CatalogueTests(SkillCopy):
    ROW = r"(?m)^\| SEC-05 \|"

    def test_row_without_its_closing_pipe_is_reported(self):
        path = self.root / "references/tests-security.md"
        lines = path.read_text(encoding="utf-8").splitlines()
        i = next(n for n, line in enumerate(lines) if line.startswith("| SEC-05 |"))
        lines[i] = lines[i].rstrip(" |")
        path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        self.assertNotEqual(self.run_script("build_signoff.py").returncode, 0)
        self.assert_reported("SEC-05")

    def test_malformed_ids_are_reported(self):
        original = (self.root / "references/tests-security.md").read_text(encoding="utf-8")
        for bad in ("sec-05", "SEC-5", "SEC-105"):
            with self.subTest(bad):
                self.edit("references/tests-security.md", self.ROW, f"| {bad} |")
                self.assertNotEqual(self.run_script("build_signoff.py").returncode, 0)
                (self.root / "references/tests-security.md").write_text(original, encoding="utf-8", newline="\n")

    def test_deleted_row_is_reported_even_after_a_rebuild(self):
        self.edit("references/tests-security.md", r"(?m)^\| SEC-15 \|.*\n", "")
        self.run_script("build_signoff.py")
        self.assert_reported("SEC-15")

    def test_blank_line_in_a_table_does_not_hide_the_rows_after_it(self):
        self.edit("references/tests-security.md", self.ROW, "\n| SEC-05 |")
        self.assertNotEqual(self.run_script("build_signoff.py").returncode, 0)
        self.assert_reported("outside the main table")

    def test_original_test_marked_as_added_is_reported(self):
        self.edit("references/tests-security.md", r"\| Penetration testing \|", "| Penetration testing (added) |")
        self.assert_reported("expected 74")

    def test_row_filed_under_the_wrong_category_is_reported(self):
        self.edit("references/tests-security.md", self.ROW, "| CORE-05 |")
        self.assertNotEqual(self.run_script("build_signoff.py").returncode, 0)

    def test_checklist_out_of_date_is_reported_and_rebuild_fixes_it(self):
        self.edit("references/tests-security.md", r"Penetration testing", "Penetration test")
        self.assert_reported("out of date")
        self.rebuild()
        self.assertEqual(self.run_script("validate_skill.py", ".").returncode, 0)

    def test_profile_prints_only_the_tests_it_can_require(self):
        before = (self.root / "templates/signoff-checklist.md").read_bytes()
        ids = {}
        for profile in ("prototype", "mvp", "production", "high"):
            result = self.run_script("build_signoff.py", "--profile", profile)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertNotIn("](../", result.stdout)
            ids[profile] = set(re.findall(r"(?m)^\| ([A-Z]+-\d\d) \|", result.stdout))
        self.assertTrue(ids["prototype"] < ids["mvp"] < ids["production"] < ids["high"])
        self.assertIn("SEC-08", ids["prototype"])       # All
        self.assertIn("GOV-15", ids["mvp"])             # MVP+
        self.assertIn("LAUNCH-05", ids["mvp"])          # Prod+, but MVP+ on a condition
        self.assertNotIn("PERF-01", ids["mvp"])         # Prod+
        self.assertNotIn("CORE-15", ids["production"])  # High
        self.assertEqual(before, (self.root / "templates/signoff-checklist.md").read_bytes())

    def test_unknown_profile_is_refused(self):
        for args in (["--profile", "tiny"], ["--profile"]):
            self.assertEqual(self.run_script("build_signoff.py", *args).returncode, 1)

    def test_failed_rebuild_leaves_the_checklist_untouched(self):
        checklist = self.root / "templates/signoff-checklist.md"
        before = checklist.read_bytes()
        self.edit("references/tests-security.md", self.ROW, "| SEC-5 |")
        self.run_script("build_signoff.py")
        self.assertEqual(checklist.read_bytes(), before)


class PackageTests(SkillCopy):
    def package(self, root=None, out="dist/uecs.zip"):
        return self.run_script("package_skill.py", ".", out, root=root)

    def names(self, root=None):
        with zipfile.ZipFile((root or self.root) / "dist/uecs.zip") as zf:
            return zf.namelist()

    def test_command_from_the_readme_builds_the_zip(self):
        command = re.search(r"python3 scripts/package_skill\.py (\S+) (\S+)",
                            (self.root / "README.md").read_text(encoding="utf-8"))
        result = self.run_script("package_skill.py", command.group(1), command.group(2))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertTrue((self.root / command.group(2)).is_file())

    def test_top_folder_is_the_skill_name_whatever_the_clone_is_called(self):
        clone = self.copy_to("clone/UECS")
        self.assertEqual(self.package(root=clone).returncode, 0)
        self.assertEqual({n.split("/")[0] for n in self.names(clone)}, {"uecs"})

    def test_only_skill_files_are_shipped(self):
        for stray in ("notes-secrets.txt", "references/customer-list.csv", "node_modules/x/index.js",
                      "venv/lib/a.py", "dist/old.zip", "references/.env", "references/.draft.md"):
            path = self.root / stray
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("stray", encoding="utf-8")
        result = self.package()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        expected = {f"uecs/{p.relative_to(REPO).as_posix()}" for part in PARTS if part not in NOT_SHIPPED
                    for p in ([REPO / part] if (REPO / part).is_file() else (REPO / part).rglob("*"))
                    if p.is_file() and "__pycache__" not in p.parts}
        self.assertEqual(set(self.names()), expected)
        self.assertIn("customer-list.csv", result.stdout, "skipped files must be named")

    def test_text_is_the_same_from_a_windows_checkout(self):
        path = self.root / "SKILL.md"
        text = path.read_text(encoding="utf-8")
        path.write_bytes(text.replace("\n", "\r\n").encode("utf-8"))
        self.assertEqual(self.package().returncode, 0)
        with zipfile.ZipFile(self.root / "dist/uecs.zip") as zf:
            self.assertNotIn(b"\r\n", zf.read("uecs/SKILL.md"))

    def test_zip_does_not_depend_on_the_computer_that_built_it(self):
        self.assertEqual(self.package().returncode, 0)
        with zipfile.ZipFile(self.root / "dist/uecs.zip") as zf:
            entries = zf.infolist()
        self.assertEqual([e.filename for e in entries], sorted(e.filename for e in entries))
        # Host system 3 is Unix. Windows would write 0, and its compressor gives other bytes.
        self.assertEqual({(e.create_system, e.compress_type, e.date_time[0]) for e in entries},
                         {(3, zipfile.ZIP_STORED, 1980)})

    def test_packaged_skill_passes_its_own_validator(self):
        self.assertEqual(self.package().returncode, 0)
        with zipfile.ZipFile(self.root / "dist/uecs.zip") as zf:
            zf.extractall(self.tmp / "installed")
        result = self.run_script("validate_skill.py", ".", root=self.tmp / "installed" / "uecs")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_refuses_to_overwrite_a_source_file(self):
        before = (self.root / "SKILL.md").read_bytes()
        self.assertNotEqual(self.package(out="SKILL.md").returncode, 0)
        self.assertEqual((self.root / "SKILL.md").read_bytes(), before)

    def test_refuses_a_link_to_a_file_outside_the_skill(self):
        secret = self.tmp / "private.md"
        secret.write_text("private", encoding="utf-8")
        try:
            os.symlink(secret, self.root / "references" / "linked.md")
        except OSError:
            self.skipTest("this account may not create symbolic links")
        self.assertNotEqual(self.package().returncode, 0)


class SourceCheckTests(SkillCopy):
    """The link checker runs against a local web server, so the test needs no internet."""

    def setUp(self):
        super().setUp()

        busy_once = iter([503])

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                code = {"/ok": 200, "/blocked": 403}.get(self.path, 404)
                self.send_response(next(busy_once, 200) if self.path == "/busy" else code)
                self.end_headers()

            def log_message(self, *args):
                pass

        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.base = f"http://127.0.0.1:{server.server_port}"

    def check(self, page, audited):
        register = self.root / "references/source-register.md"
        register.write_text(f"**Audit date: {audited}**\n\n| ID | Source |\n|---|---|\n"
                            f"| T-1 | [page]({self.base}{page}) |\n", encoding="utf-8")
        return self.run_script("check_sources.py")

    def test_working_links_and_a_recent_audit_pass(self):
        result = self.check("/ok", date.today())
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_dead_link_fails(self):
        result = self.check("/gone", date.today())
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("/gone", result.stdout)

    def test_site_that_is_busy_for_a_moment_gets_a_second_try(self):
        result = self.check("/busy", date.today())
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_site_that_blocks_scripts_is_listed_for_a_manual_check(self):
        result = self.check("/blocked", date.today())
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("/blocked", result.stdout)

    def test_old_audit_fails(self):
        result = self.check("/ok", date.today() - timedelta(days=200))
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("audit", result.stdout.lower())


class RepositoryTests(unittest.TestCase):
    """The repository follows the CI advice it gives in references/security.md."""

    def workflows(self):
        files = sorted((REPO / ".github" / "workflows").glob("*.yml"))
        self.assertTrue(files, "no CI workflow found")
        return [(f.name, f.read_text(encoding="utf-8")) for f in files]

    def test_actions_are_pinned_to_a_full_commit_hash(self):
        for name, text in self.workflows():
            for used in re.findall(r"uses:\s*(\S+)", text):
                self.assertRegex(used, r"@[0-9a-f]{40}$", name)

    def test_workflow_token_is_read_only(self):
        for name, text in self.workflows():
            self.assertRegex(text, r"(?m)^permissions:\n  contents: read$", name)
            self.assertNotIn("write", text, name)
            self.assertNotIn("pull_request_target", text, name)

    def test_eval_cases_are_complete(self):
        for line in (REPO / "evals/cases.jsonl").read_text(encoding="utf-8").splitlines():
            case = json.loads(line)
            self.assertIsInstance(case["should_trigger"], bool, case["id"])
            self.assertTrue(case["prompt"].strip() and case["expected"], case["id"])


if __name__ == "__main__":
    unittest.main()

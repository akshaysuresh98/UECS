"""Tests for the five audit scripts: python -m unittest discover -s tests

Every rule has a sample that must be found and a near miss that must not be.
"""
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SHA = "3d3c42e5aac5ba805825da76410c181273ba90b1"
DIGEST = "sha256:" + "a" * 64


class ScriptCase(unittest.TestCase):
    script = None

    def setUp(self):
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve() / "project"
        self.root.mkdir()

    def write(self, rel, content):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, bytes):
            path.write_bytes(content)
        else:
            path.write_text(content, encoding="utf-8", newline="\n")
        return path

    def run_audit(self, *args, code=None):
        """Run the script and return its JSON report. The report always comes with the exit code."""
        result = subprocess.run(
            [sys.executable, str(REPO / "scripts" / self.script), str(self.root), "--json", "-", *map(str, args)],
            capture_output=True, text=True, encoding="utf-8", timeout=60)
        if code is not None:
            self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        if result.returncode == 2:
            return result
        report = json.loads(result.stdout)
        self.assertEqual(result.returncode, 1 if any(f["level"] == "fail" for f in report["findings"]) else 0)
        return report

    def found(self, report, rule, level=None):
        return [f for f in report["findings"] if f["rule"] == rule and level in (None, f["level"])]

    def assert_found(self, report, rule, level, *words):
        hits = self.found(report, rule, level)
        self.assertTrue(hits, f"no {level} {rule} in {report['findings']}")
        text = json.dumps(hits)
        for word in words:
            self.assertIn(word, text)

    def assert_clear(self, report, rule):
        self.assertEqual(self.found(report, rule), [])


class GitCase(ScriptCase):
    def git(self, *args):
        env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.com",
               "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.com",
               "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}
        done = subprocess.run(["git", "-c", "init.defaultBranch=main", "-c", "commit.gpgsign=false",
                               "-c", "core.autocrlf=false", *args],
                              cwd=self.root, capture_output=True, text=True, env=env, timeout=60)
        self.assertEqual(done.returncode, 0, done.stderr)
        return done.stdout.strip()

    def commit(self, message="change"):
        self.git("add", "-A")
        self.git("commit", "-q", "--allow-empty", "-m", message)

    def start_repo(self):
        self.git("init", "-q")
        self.write("README.md", "# Project\n")
        self.commit("first")

    def database(self, rel):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        with sqlite3.connect(path) as db:
            db.execute("create table people(name text)")
        db.close()


@unittest.skipUnless(shutil.which("git"), "git is not installed")
class TopologyTests(GitCase):
    script = "audit_repo_topology.py"

    def test_clean_repository_passes(self):
        self.start_repo()
        self.git("branch", "feature")
        report = self.run_audit(code=0)
        self.assertEqual(report["findings"], [])

    def test_folder_without_git_is_an_error_not_a_pass(self):
        self.assertIn("git", self.run_audit(code=2).stderr)

    def test_branch_with_unrelated_history_fails(self):
        self.start_repo()
        self.git("checkout", "-q", "--orphan", "rewrite")
        self.commit("unrelated")
        self.git("checkout", "-q", "main")
        self.assert_found(self.run_audit(code=1), "orphan-branch", "fail", "rewrite")

    def test_pages_branch_is_only_a_lead(self):
        self.start_repo()
        self.git("checkout", "-q", "--orphan", "gh-pages")
        self.commit("site")
        self.git("checkout", "-q", "main")
        self.assert_found(self.run_audit(code=0), "orphan-branch", "check", "gh-pages")

    def test_shallow_clone_says_branches_were_not_checked(self):
        self.start_repo()
        self.commit("second")
        source = self.root
        self.root = source.parent / "shallow"
        subprocess.run(["git", "clone", "-q", "--depth", "1", source.as_uri(), str(self.root)],
                       check=True, capture_output=True, timeout=60)
        report = self.run_audit(code=0)
        self.assertTrue(any("shallow" in note for note in report["not_checked"]), report)

    def test_copied_package_fails_and_a_different_one_with_the_same_name_is_a_lead(self):
        self.start_repo()
        for base in ("engine", "product/engine"):
            self.write(f"{base}/__init__.py", "NAME = 'engine'\n")
            self.write(f"{base}/score.py", "def score(x):\n    return x + 1\n")
        for base, body in (("a/tools", "ONE = 1\n"), ("b/tools", "TWO = 2\n")):
            self.write(f"{base}/__init__.py", body)
        self.commit()
        report = self.run_audit(code=1)
        self.assert_found(report, "duplicate-package", "fail", "product/engine")
        self.assert_found(report, "duplicate-package", "check", "a/tools")

    def test_test_folders_with_the_same_name_are_not_packages_to_compare(self):
        self.start_repo()
        for base in ("a/tests", "b/tests"):
            self.write(f"{base}/__init__.py", "")
        self.commit()
        self.assert_clear(self.run_audit(code=0), "duplicate-package")

    def test_two_node_packages_with_one_name_are_reported(self):
        self.start_repo()
        self.write("package.json", '{"name": "web"}')
        self.write("old/package.json", '{"name": "web"}')
        self.commit()
        self.assert_found(self.run_audit(code=0), "duplicate-package", "check", "old/package.json")

    def test_tracked_database_fails_with_its_size(self):
        self.start_repo()
        self.database("data/customers.db")
        self.commit()
        report = self.run_audit(code=1)
        self.assert_found(report, "tracked-data-file", "fail", "data/customers.db", "bytes")

    def test_database_hidden_behind_another_ending_is_found(self):
        self.start_repo()
        self.database("data/cache.bin")
        self.commit()
        self.assert_found(self.run_audit(code=1), "tracked-data-file", "fail", "data/cache.bin")

    def test_fixture_database_and_untracked_database_are_left_alone(self):
        self.start_repo()
        self.database("tests/fixtures/sample.db")
        self.commit()
        self.database("local.db")
        self.assert_clear(self.run_audit(code=0), "tracked-data-file")

    def test_csv_is_a_lead(self):
        self.start_repo()
        self.write("leads.csv", "email\na@example.com\n")
        self.commit()
        self.assert_found(self.run_audit(code=0), "tracked-data-file", "check", "leads.csv")

    def test_packaged_code_is_a_lead(self):
        self.start_repo()
        self.write("vendor-wheels/driver-1.0-py3-none-any.whl", b"PK\x03\x04")
        self.commit()
        self.assert_found(self.run_audit(code=0), "tracked-data-file", "check", "driver-1.0", "publisher")

    def test_deleted_database_is_still_reported_from_history(self):
        self.start_repo()
        self.database("old.sqlite3")
        self.commit()
        (self.root / "old.sqlite3").unlink()
        self.commit()
        self.assert_found(self.run_audit(code=0), "data-file-in-history", "check", "old.sqlite3")

    def test_reviewed_file_passes_until_it_changes(self):
        import hashlib
        self.start_repo()
        self.database("seed.db")
        self.commit()
        digest = hashlib.sha256((self.root / "seed.db").read_bytes()).hexdigest()
        reviewed = self.root.parent / "reviewed.json"
        reviewed.write_text(json.dumps({"files": [{"path": "seed.db", "sha256": digest, "note": "made-up rows"}]}))
        self.assert_clear(self.run_audit("--reviewed", reviewed, code=0), "tracked-data-file")
        with sqlite3.connect(self.root / "seed.db") as db:
            db.execute("insert into people values ('new')")
        db.close()
        self.commit()
        self.assert_found(self.run_audit("--reviewed", reviewed, code=1), "tracked-data-file", "fail", "changed")

    def test_reviewed_entry_without_a_note_is_refused(self):
        self.start_repo()
        reviewed = self.root.parent / "reviewed.json"
        reviewed.write_text(json.dumps({"files": [{"path": "seed.db", "sha256": "0" * 64}]}))
        self.assertIn("note", self.run_audit("--reviewed", reviewed, code=2).stderr)

    def test_tests_left_out_of_ci_are_reported(self):
        self.start_repo()
        self.write(".github/workflows/ci.yml", "jobs:\n  t:\n    steps:\n      - run: |\n          pytest \\\n"
                                               "            --ignore=tests/test_db.py\n"
                                               "      - run: pytest -k \"not slow\"\n")
        self.write("pyproject.toml", '[tool.pytest.ini_options]\naddopts = "--deselect tests/test_ui.py"\n')
        self.commit()
        report = self.run_audit(code=0)
        self.assert_found(report, "tests-left-out", "check", "--ignore=tests/test_db.py", "not slow", "test_ui.py")

    def test_ignore_flag_of_another_tool_is_not_a_left_out_test(self):
        self.start_repo()
        self.write(".github/workflows/ci.yml", "jobs:\n  t:\n    steps:\n      - run: npm ci --ignore-scripts\n"
                                               "      - run: flake8 --ignore=E501\n      - run: pytest\n")
        self.commit()
        self.assert_clear(self.run_audit(code=0), "tests-left-out")

    def test_test_file_filtered_out_of_a_list_is_reported(self):
        self.start_repo()
        self.write(".github/workflows/ci.yml", "jobs:\n  t:\n    steps:\n      - run: |\n"
                                               "          files=$(ls tests/*.py | grep -v web)\n          python run.py $files\n"
                                               "          files=$(echo \"$files\" | grep -v '^tests.slow$')\n"
                                               "          names=$(ls src | grep -v draft)\n")
        self.commit()
        report = self.run_audit(code=0)
        self.assertEqual([f["line"] for f in self.found(report, "tests-left-out", "check")], [5, 7])
        self.assert_found(report, "tests-left-out", "check", "grep -v web", "^tests.slow$")

    def test_test_command_that_cannot_fail_is_a_failure(self):
        self.start_repo()
        self.write(".github/workflows/ci.yml", "jobs:\n  t:\n    steps:\n      - run: pytest -q || true\n")
        self.commit()
        self.assert_found(self.run_audit(code=1), "tests-cannot-fail", "fail")

    def test_shipped_version_outside_the_supported_range_fails(self):
        self.start_repo()
        self.write("pyproject.toml", '[project]\nname = "x"\nrequires-python = ">=3.12,<3.15"\n')
        self.write("Dockerfile", "FROM python:3.11-slim\n")
        self.commit()
        self.assert_found(self.run_audit(code=1), "version-mismatch", "fail", "3.11", ">=3.12,<3.15")

    def test_shipped_version_that_ci_never_runs_is_a_lead(self):
        self.start_repo()
        self.write("Dockerfile", "FROM node:22-alpine\n")
        self.write(".github/workflows/ci.yml", "jobs:\n  t:\n    strategy:\n      matrix:\n        node-version: [20, 24]\n"
                                               "    steps:\n      - run: npm test\n")
        self.commit()
        self.assert_found(self.run_audit(code=0), "version-mismatch", "check", "22")

    def test_matching_versions_pass(self):
        self.start_repo()
        self.write("pyproject.toml", '[project]\nname = "x"\nrequires-python = ">=3.12"\n')
        self.write("Dockerfile", "FROM python:3.13-slim AS base\nFROM base\n")
        self.write(".github/workflows/ci.yml", 'jobs:\n  t:\n    strategy:\n      matrix:\n        python: ["3.12", "3.13"]\n'
                                               "    steps:\n      - uses: actions/setup-python@v6\n        with:\n"
                                               "          python-version: ${{ matrix.python }}\n")
        self.commit()
        self.assert_clear(self.run_audit(code=0), "version-mismatch")

    def test_settings_inside_the_repository_do_not_run_commands(self):
        self.start_repo()
        marker = self.root.parent / "ran"
        hook = self.write("evil.sh", f"#!/bin/sh\ntouch '{marker.as_posix()}'\n")
        hook.chmod(0o755)
        self.git("config", "core.fsmonitor", hook.as_posix())
        code = "import sys; sys.path.insert(0, sys.argv[1]); import audit_repo_topology as a; a.git(sys.argv[2], 'status')"
        subprocess.run([sys.executable, "-c", code, str(REPO / "scripts"), str(self.root)], check=True, timeout=60)
        self.run_audit()
        self.assertFalse(marker.exists(), "the audit ran a program named in the repository's own settings")


class SpecTests(ScriptCase):
    script = "audit_spec_integrity.py"

    def test_whole_document_passes(self):
        self.write("PRD.md", "# Plan\n\n## 1. Scope\n\nSee Section 2 and [scope](#1-scope).\n\n## 2. Limits\n\n"
                             "| A | B |\n|---|---|\n| 1 | 2 |\n")
        self.assertEqual(self.run_audit(code=0)["findings"], [])

    def test_no_documents_is_an_error_not_a_pass(self):
        self.assertIn("Markdown", self.run_audit(code=2).stderr)

    def test_links_to_missing_files_and_headings_fail(self):
        self.write("PRD.md", "# Plan\n\n[a](missing.md) [b](#nowhere) [c](https://example.com/x)\n")
        report = self.run_audit(code=1)
        self.assert_found(report, "broken-link", "fail", "missing.md", "#nowhere")
        self.assertEqual(len(self.found(report, "broken-link")), 2)

    def test_link_inside_a_code_block_is_not_checked(self):
        self.write("PRD.md", "# Plan\n\n```\n[a](missing.md)\n```\n\nUse `[b](gone.md)`.\n")
        self.assert_clear(self.run_audit(code=0), "broken-link")

    def test_reference_to_a_section_that_does_not_exist_fails(self):
        self.write("PRD.md", "# Plan\n\n## 1. Scope\n\nLimits are in Section 7.2.\n\n## 2. Limits\n\nDone.\n")
        self.assert_found(self.run_audit(code=1), "missing-section", "fail", "7.2")

    def test_section_of_another_document_is_not_our_section(self):
        self.write("PRD.md", "# Plan\n\n## 1. Scope\n\nSection 13 of the AGPL and GDPR section 17 apply, and so do v2.2 section 48 and `old.md` section 50.\n\n## 2. Limits\n\nDone.\n")
        self.assert_clear(self.run_audit(code=0), "missing-section")

    def test_decision_record_that_nobody_wrote_fails(self):
        self.write("PRD.md", "# Plan\n\nAs ADR-3 and ADR-4 decided.\n")
        self.write("docs/adr/ADR-3-database.md", "# ADR-3: database\n\nPostgres.\n")
        report = self.run_audit(code=1)
        self.assert_found(report, "missing-decision", "fail", "ADR-4")
        self.assertNotIn("ADR-3 ", json.dumps(self.found(report, "missing-decision")))

    def test_code_block_left_open_fails(self):
        self.write("PRD.md", "# Plan\n\n```python\nprint(1)\n")
        self.assert_found(self.run_audit(code=1), "open-code-block", "fail")

    def test_longer_fence_may_hold_a_shorter_one(self):
        self.write("PRD.md", "# Plan\n\n````markdown\n```\n[a](gone.md)\n```\n[b](gone.md)\n````\n\nDone.\n")
        self.assertEqual(self.run_audit(code=0)["findings"], [])

    def test_table_cut_off_at_the_end_fails(self):
        self.write("PRD.md", "# Plan\n\n| A | B | C |\n|---|---|---|\n| 1 | 2 | 3 |\n| 4 | unfin")
        self.assert_found(self.run_audit(code=1), "cut-off-table", "fail")

    def test_uneven_row_in_the_middle_is_a_lead(self):
        self.write("PRD.md", "# Plan\n\n| A | B |\n|---|---|\n| 1 |\n| 1 | 2 |\n\nDone.\n")
        report = self.run_audit(code=0)
        self.assert_found(report, "uneven-table", "check")

    def test_escaped_pipe_does_not_make_a_new_cell(self):
        self.write("PRD.md", "# Plan\n\n| A | B |\n|---|---|\n| a \\| b | `x \\| y` |\n")
        self.assertEqual(self.run_audit(code=0)["findings"], [])

    def test_placeholder_is_a_lead_and_fails_a_final_document(self):
        self.write("PRD.md", "# Plan\n\nThe limit is TBD.\n")
        self.assert_found(self.run_audit(code=0), "placeholder", "check", "TBD")
        self.assert_found(self.run_audit("--final", code=1), "placeholder", "fail", "TBD")

    def test_placeholder_word_in_code_is_left_alone(self):
        self.write("PRD.md", "# Plan\n\nSearch for `TODO` in the code.\n")
        self.assert_clear(self.run_audit("--final", code=0), "placeholder")

    def test_documents_that_disagree_on_a_number_are_reported(self):
        self.write("AGENTS.md", "# Agents\n\nThe request body limit is 1 MB.\n")
        self.write("DEPLOY.md", "# Deploy\n\nSet the maximum request body size to 10 MB.\n")
        self.assert_found(self.run_audit(code=0), "numbers-disagree", "check", "AGENTS.md", "DEPLOY.md")

    def test_same_number_in_another_unit_agrees(self):
        self.write("AGENTS.md", "# Agents\n\nThe upstream timeout is 60 seconds.\n")
        self.write("DEPLOY.md", "# Deploy\n\nThe upstream timeout is 1 minute.\n")
        self.assert_clear(self.run_audit(code=0), "numbers-disagree")

    def test_lowest_supported_version_does_not_clash_with_the_one_used(self):
        self.write("README.md", "# Use\n\nNeeds Python 3.11 or newer.\n")
        self.write("DEPLOY.md", "# Deploy\n\nThe image runs Python 3.13.\n")
        self.assert_clear(self.run_audit(code=0), "numbers-disagree")
        self.write("AGENTS.md", "# Agents\n\nWe run Python 3.12.\n")
        self.assert_found(self.run_audit(code=0), "numbers-disagree", "check", "3.12", "3.13")

    def test_uecs_passes_its_own_check(self):
        self.root = REPO
        self.run_audit(code=0)


class StaticTests(ScriptCase):
    script = "audit_db_and_network_static.py"

    def scan(self, rel, body, code=None):
        self.write(rel, body)
        return self.run_audit(code=code)

    def test_no_source_code_is_an_error_not_a_pass(self):
        self.write("notes.txt", "hello")
        self.assertIn("source", self.run_audit(code=2).stderr)

    def test_setting_that_stays_on_a_shared_connection_fails(self):
        self.write("app/pool.py", "from psycopg_pool import ConnectionPool\n")
        for body in ("db.execute('SET search_path TO ' + tenant)\n",
                     "db.execute(f\"SET app.tenant_id = '{tenant}'\")\n",
                     "db.execute('SET ROLE ' + tenant)\n",
                     "db.execute(\"select set_config('app.tenant_id', %s, false)\", [tenant])\n"):
            with self.subTest(body=body):
                self.assert_found(self.scan("app/db.py", body, code=1), "session-setting", "fail", "app/db.py")

    def test_same_setting_is_a_lead_when_nothing_shows_a_shared_connection(self):
        report = self.scan("app/db.py", "from concurrent.futures import ThreadPoolExecutor as Pool\npool = Pool()\n"
                                        "conn = open_one()\nconn.execute('SET search_path TO ' + tenant)\n", code=0)
        self.assert_found(report, "session-setting", "check", "share")

    def test_ways_to_share_a_connection_are_known(self):
        body = "db.execute('SET search_path TO ' + tenant)\n"
        for name, text in (("deploy.yml", "image: edoburu/pgbouncer\n"), ("m.py", "engine = create_engine(url)\n"), ("s.py", "CONN_MAX_AGE = 600\n"),
                           ("k.js", "const db = knex({client: 'pg'})\n"), ("p.ts", "const pool = new Pool({max: 5})\n")):
            with self.subTest(text=text):
                self.write(name, text)
                self.assert_found(self.scan("app/db.py", body, code=1), "session-setting", "fail")
                (self.root / name).unlink()

    def test_setting_that_ends_with_the_transaction_passes(self):
        report = self.scan("app/db.py", '"""SET search_path = x would leak here."""\n'
                                        "db.execute(\"SET LOCAL app.tenant_id = 'a'\")\n"
                                        "db.execute(\"select set_config('app.tenant_id', %s, true)\", [t])\n"
                                        "db.execute('UPDATE docs SET role = 1')\n"
                                        "db.execute('SET LOCAL ROLE reader')\n"
                                        "label = 'Set role'\nhelp = 'Set example.com to active'\n", code=0)
        self.assert_clear(report, "session-setting")

    def test_same_rule_in_typescript(self):
        report = self.scan("src/db.ts", "const db = new Pool({})\nawait db.query(`SET search_path TO ${tenant}`)\n", code=1)
        self.assert_found(report, "session-setting", "fail", "src/db.ts")

    def test_migration_may_set_the_search_path(self):
        self.write("app/x.py", "x = 1\n")
        report = self.scan("migrations/001.py", "op.execute('SET search_path TO public')\n", code=0)
        self.assert_clear(report, "session-setting")

    def test_key_that_skips_row_rules_is_a_lead_on_the_server_and_a_failure_in_the_browser(self):
        report = self.scan("api/admin.ts", "createClient(url, process.env.SUPABASE_SERVICE_ROLE_KEY)\n", code=0)
        self.assert_found(report, "rule-skipping-key", "check")
        report = self.scan("web/client.ts", "createClient(url, process.env.NEXT_PUBLIC_SERVICE_ROLE_KEY)\n", code=1)
        self.assert_found(report, "rule-skipping-key", "fail", "web/client.ts")

    def test_connections_that_do_not_check_the_server_fail(self):
        for rel, body in (("a.py", "dsn = 'postgresql://db.example.com/x?sslmode=prefer'\n"),
                          ("a.py", "requests.get('https://example.com', verify=False)\n"),
                          ("a.py", "ctx.verify_mode = ssl.CERT_NONE\n"),
                          ("a.py", "ctx.check_hostname = False\n"),
                          ("a.py", "ctx = ssl._create_unverified_context()\n"),
                          ("b.js", "new Pool({ ssl: { rejectUnauthorized: false } })\n")):
            with self.subTest(body=body):
                self.assert_found(self.scan(rel, body, code=1), "unverified-connection", "fail", rel)
                (self.root / rel).unlink()

    def test_weak_default_for_a_missing_setting_fails(self):
        for body in ("mode = options.get('sslmode', 'prefer')\n", "def connect(host, *, sslmode='allow'):\n    pass\n",
                     "mode = options.pop('sslmode', None) or 'prefer'\n", "psycopg.connect(host=h, sslmode='disable')\n",
                     "settings = {'host': h, 'sslmode': 'prefer'}\n"):
            with self.subTest(body=body):
                self.assert_found(self.scan("a.py", body, code=1), "unverified-connection", "fail", "a.py")

    def test_encrypted_but_unverified_is_a_lead(self):
        report = self.scan("a.py", "dsn = 'postgresql://db.example.com/x?sslmode=require'\n", code=0)
        self.assert_found(report, "unverified-connection", "check")

    def test_verified_and_local_connections_pass(self):
        report = self.scan("a.py", "a = 'postgresql://db.example.com/x?sslmode=verify-full'\n"
                                   "b = 'postgresql://localhost/x?sslmode=disable'\n"
                                   "requests.get('https://example.com', verify=True)\n", code=0)
        self.assert_clear(report, "unverified-connection")

    def test_listening_on_every_address_is_a_lead(self):
        report = self.scan("a.py", "app.run(host='0.0.0.0')\n", code=0)
        self.assert_found(report, "open-bind", "check")

    def test_yaml_load_without_a_safe_loader_fails(self):
        self.assert_found(self.scan("a.py", "yaml.load(text)\n", code=1), "unsafe-call", "fail", "yaml.load")

    def test_calls_that_run_or_draw_outside_text_are_leads(self):
        self.write("b.js", "el.innerHTML = data.name;\nnew Function(code)();\n")
        report = self.scan("a.py", "eval(text)\npickle.loads(blob)\n", code=0)
        self.assert_found(report, "unsafe-call", "check", "eval", "pickle.loads", "innerHTML", "new Function")

    def test_safe_versions_pass(self):
        self.write("b.js", "el.innerHTML = '';\nel.textContent = data.name;\nretrieval(x);\n")
        report = self.scan("a.py", "yaml.load(text, Loader=yaml.SafeLoader)\nyaml.safe_load(text)\n"
                                   "ast.literal_eval(text)\nmodel.eval()\n", code=0)
        self.assert_clear(report, "unsafe-call")

    def test_fetch_of_an_address_from_a_variable_is_a_lead(self):
        self.write("b.ts", "const r = await fetch(req.query.url)\n")
        report = self.scan("a.py", "def f(url):\n    return requests.get(url)\n", code=0)
        self.assertEqual(len(self.found(report, "steerable-fetch", "check")), 2)

    def test_one_fetch_is_reported_once_and_a_page_in_the_browser_not_at_all(self):
        self.write("page.html", "<script>\nfetch(path)\n</script>\n")
        report = self.scan("a.py", "import urllib.request\ndef f(url):\n    req = urllib.request.Request(url)\n"
                                   "    return urllib.request.urlopen(req)\n", code=0)
        self.assertEqual([f["line"] for f in self.found(report, "steerable-fetch")], [3])

    def test_fetch_of_a_fixed_host_or_with_an_address_check_passes(self):
        self.write("b.ts", "await fetch(`https://api.example.com/v1/${id}`)\nawait fetch('/api/x')\n")
        self.write("c.py", "import ipaddress\ndef f(url):\n    check(ipaddress.ip_address(host))\n    return requests.get(url)\n")
        report = self.scan("a.py", "requests.get('https://api.example.com')\nrequests.get(f'https://api.example.com/{x}')\n", code=0)
        self.assert_clear(report, "steerable-fetch")

    def test_accepted_line_needs_a_reason(self):
        report = self.scan("a.py", "yaml.load(text)  # uecs-ok: file is built by us in this step\n", code=0)
        self.assert_clear(report, "unsafe-call")
        self.assertEqual(report["accepted"], 1)
        self.assert_found(self.scan("a.py", "yaml.load(text)  # uecs-ok:\n", code=1), "unsafe-call", "fail")

    def test_tests_and_installed_packages_are_skipped_and_said_so(self):
        self.write("node_modules/x/index.js", "el.innerHTML = a;\n")
        self.write("app/x.py", "x = 1\n")
        report = self.scan("tests/test_a.py", "yaml.load(text)\n", code=0)
        self.assertEqual(report["findings"], [])
        self.assertTrue(any("test" in note for note in report["not_checked"]))
        self.assert_found(self.run_audit("--include-tests", code=1), "unsafe-call", "fail", "tests/test_a.py")

    def test_file_that_cannot_be_read_as_python_is_named(self):
        self.write("new.py", "x = 1\n")
        report = self.scan("old.py", "print 'hello'\n", code=0)
        self.assertTrue(any("old.py" in note for note in report["not_checked"]))

    def test_scanned_code_is_never_run(self):
        marker = self.root.parent / "ran"
        self.scan("a.py", f"open({str(marker)!r}, 'w').write('x')\n")
        self.assertFalse(marker.exists())


class LicenceTests(ScriptCase):
    script = "audit_licenses.py"

    def install(self, name, version="1.0", requires=(), **meta):
        folder = f".venv/lib/python3.12/site-packages/{name.replace('-', '_')}-{version}.dist-info/METADATA"
        lines = ["Metadata-Version: 2.4", f"Name: {name}", f"Version: {version}"]
        lines += [f"{key.replace('_', '-')}: {value}" for key, value in meta.items()]
        lines += [f"Requires-Dist: {r}" for r in requires]
        self.write(folder, "\n".join(lines) + "\n\n")

    def project(self, *deps):
        self.write("pyproject.toml", "[project]\nname = \"x\"\ndependencies = " + json.dumps(list(deps)) + "\n")

    def test_no_dependency_file_is_an_error_not_a_pass(self):
        self.assertIn("dependency", self.run_audit(code=2).stderr)

    def test_allowed_licences_pass(self):
        self.project("alpha>=1", "beta", "gamma")
        self.install("alpha", License_Expression="MIT")
        self.install("beta", Classifier="License :: OSI Approved :: Apache Software License")
        self.install("gamma", License_Expression="MIT OR GPL-3.0-only")
        report = self.run_audit(code=0)
        self.assertEqual(report["findings"], [])

    def test_copyleft_fails_even_when_only_a_dependency_brings_it_in(self):
        self.project("alpha")
        self.install("alpha", requires=["beta>=1", "omega; extra == 'docs'"], License_Expression="MIT")
        self.install("beta", License_Expression="AGPL-3.0-or-later")
        report = self.run_audit(code=1)
        self.assert_found(report, "licence-not-allowed", "fail", "beta", "AGPL-3.0-or-later")
        self.assertNotIn("omega", json.dumps(report["findings"]))

    def test_package_needed_only_elsewhere_is_named_but_does_not_fail(self):
        self.project("alpha")
        self.install("alpha", requires=["oldshim; python_version < '3.8'"], License_Expression="MIT")
        report = self.run_audit(code=0)
        self.assertTrue(any("oldshim" in note for note in report["not_checked"]), report["not_checked"])

    def test_extra_that_was_asked_for_is_followed(self):
        self.project("alpha[socks]")
        self.install("alpha", requires=["proxy; extra == 'socks'", "sphinx; extra == 'docs'"], License_Expression="MIT")
        self.install("proxy", License_Expression="GPL-2.0-only")
        report = self.run_audit(code=1)
        self.assert_found(report, "licence-not-allowed", "fail", "proxy")
        self.assertEqual(len(report["findings"]), 1)

    def test_both_halves_of_an_and_must_be_allowed(self):
        self.project("alpha")
        self.install("alpha", License_Expression="MIT AND (GPL-2.0-only OR SSPL-1.0)")
        self.assert_found(self.run_audit(code=1), "licence-not-allowed", "fail", "alpha")

    def test_package_that_is_not_installed_is_unknown_and_fails(self):
        self.project("ghost")
        self.assert_found(self.run_audit(code=1), "licence-unknown", "fail", "ghost", "not installed")

    def test_package_that_states_no_licence_fails(self):
        self.project("alpha")
        self.install("alpha")
        self.assert_found(self.run_audit(code=1), "licence-unknown", "fail", "alpha")

    def test_exception_needs_the_same_licence_and_a_reason(self):
        self.project("alpha")
        self.install("alpha", License_Expression="LGPL-3.0-only")
        entry = {"package": "alpha", "license": "LGPL-3.0-only", "reason": "linked, not changed", "reviewed_by": "Sam"}
        self.write("license_exceptions.json", json.dumps({"exceptions": [entry]}))
        report = self.run_audit(code=0)
        self.assertEqual(report["accepted"], 1)
        self.write("license_exceptions.json", json.dumps({"exceptions": [{**entry, "license": "MIT"}]}))
        self.assert_found(self.run_audit(code=1), "licence-not-allowed", "fail")
        self.write("license_exceptions.json", json.dumps({"exceptions": [{"package": "alpha", "license": "LGPL-3.0-only"}]}))
        self.assertIn("reason", self.run_audit(code=2).stderr)

    def test_owner_can_set_the_allowed_list(self):
        self.project("alpha")
        self.install("alpha", License_Expression="MPL-2.0")
        self.run_audit(code=1)
        self.write("license_exceptions.json", json.dumps({"allowed": ["MIT", "MPL-2.0"]}))
        self.run_audit(code=0)

    def test_optional_extras_are_named_and_read_when_asked(self):
        self.write("pyproject.toml", '[project]\nname = "x"\ndependencies = []\n\n[project.optional-dependencies]\npg = ["alpha"]\n')
        self.install("alpha", License_Expression="GPL-3.0-only")
        report = self.run_audit(code=0)
        self.assertTrue(any("pg" in note for note in report["not_checked"]), report["not_checked"])
        self.assert_found(self.run_audit("--extra", "pg", code=1), "licence-not-allowed", "fail", "alpha")
        self.assertIn("nope", self.run_audit("--extra", "nope", code=2).stderr)

    def test_report_says_how_many_packages_were_read(self):
        self.project()
        self.assertTrue(any(note.startswith("0 package") for note in self.run_audit(code=0)["checked"]))

    def test_requirements_file_is_read(self):
        self.write("requirements.txt", "# pinned\nalpha==1.0 \\\n    --hash=sha256:00\n-r more.txt\n")
        self.write("more.txt", "beta==2\n")
        self.install("alpha", License_Expression="MIT")
        self.install("beta", License_Expression="GPL-3.0-only")
        self.assert_found(self.run_audit(code=1), "licence-not-allowed", "fail", "beta")

    def test_npm_lockfile_checks_runtime_packages_only(self):
        self.write("package-lock.json", json.dumps({"lockfileVersion": 3, "packages": {
            "": {"name": "web"},
            "node_modules/good": {"version": "1.0.0", "license": "ISC"},
            "node_modules/bad": {"version": "1.0.0", "license": "SSPL-1.0"},
            "node_modules/tool": {"version": "1.0.0", "license": "GPL-3.0", "dev": True}}}))
        report = self.run_audit(code=1)
        self.assertEqual([f["message"].split()[0] for f in report["findings"]], ["bad"])


class CiTests(ScriptCase):
    script = "audit_ci_supply_chain.py"
    TOP = "on: pull_request\npermissions:\n  contents: read\njobs:\n  t:\n    steps:\n"

    def workflow(self, steps, top=None, code=None):
        self.write(".github/workflows/ci.yml", (top or self.TOP) + steps)
        return self.run_audit(code=code)

    def test_nothing_to_check_is_an_error_not_a_pass(self):
        self.assertIn("workflow", self.run_audit(code=2).stderr)

    def test_pinned_workflow_and_image_pass(self):
        self.write("Dockerfile", f"FROM python:3.13-slim@{DIGEST} AS build\nRUN pip install --require-hashes -r r.txt\n"
                                 "FROM build\nUSER app\n")
        report = self.workflow(f"      - uses: actions/checkout@{SHA} # v7\n      - uses: ./.github/actions/local\n"
                               f"      - uses: docker://alpine@{DIGEST}\n      - run: npm ci\n", code=0)
        self.assertEqual(report["findings"], [])

    def test_action_on_a_tag_or_branch_fails(self):
        report = self.workflow("      - uses: actions/checkout@v7\n      - uses: other/tool@main\n"
                               "      - uses: docker://alpine:3\n", code=1)
        self.assertEqual(len(self.found(report, "unpinned-action", "fail")), 3)

    def test_commented_out_action_is_ignored(self):
        self.assert_clear(self.workflow("      # - uses: actions/checkout@v7\n      - run: ls\n", code=0), "unpinned-action")

    def test_outsiders_code_with_repository_rights_fails(self):
        top = self.TOP.replace("pull_request", "pull_request_target")
        report = self.workflow(f"      - uses: actions/checkout@{SHA}\n        with:\n"
                               "          ref: ${{ github.event.pull_request.head.sha }}\n", top=top, code=1)
        self.assert_found(report, "outside-code-with-rights", "fail", '"line": 9')

    def test_same_checkout_without_those_rights_passes(self):
        report = self.workflow(f"      - uses: actions/checkout@{SHA}\n        with:\n"
                               "          ref: ${{ github.event.pull_request.head.sha }}\n", code=0)
        self.assert_clear(report, "outside-code-with-rights")

    def test_privileged_trigger_alone_is_a_lead(self):
        top = self.TOP.replace("on: pull_request", "on:\n  pull_request_target:\n    types: [labeled]")
        self.assert_found(self.workflow("      - run: ls\n", top=top, code=0), "outside-code-with-rights", "check")

    def test_outside_text_inside_a_command_fails(self):
        report = self.workflow("      - run: |\n          echo hi\n          echo \"${{ github.event.issue.title }}\"\n", code=1)
        self.assert_found(report, "outside-text-in-command", "fail", '"line": 9')

    def test_outside_text_in_a_comment_of_a_command_fails_too(self):
        """GitHub fills in ${{ }} before the shell sees the comment, and the text can hold a new line."""
        report = self.workflow("      - run: |\n          # ${{ github.event.issue.title }}\n          ls\n", code=1)
        self.assert_found(report, "outside-text-in-command", "fail", '"line": 8')

    def test_outside_text_through_an_environment_variable_passes(self):
        report = self.workflow("      - env:\n          TITLE: ${{ github.event.issue.title }}\n        run: echo \"$TITLE\"\n", code=0)
        self.assert_clear(report, "outside-text-in-command")

    def test_token_rights(self):
        self.assert_found(self.workflow("      - run: ls\n", top="on: push\njobs:\n  t:\n    steps:\n", code=0),
                          "token-rights", "check")
        self.assert_found(self.workflow("      - run: ls\n", top="on: push\npermissions: write-all\njobs:\n  t:\n    steps:\n", code=1),
                          "token-rights", "fail")

    def test_printed_secret_is_a_lead(self):
        self.assert_found(self.workflow("      - run: echo ${{ secrets.KEY }}\n", code=0), "printed-secret", "check")

    def test_base_image_without_a_digest_fails(self):
        self.write("Dockerfile", "FROM --platform=linux/amd64 python:3.13-slim\nUSER app\n")
        self.assert_found(self.run_audit(code=1), "unpinned-image", "fail", "python:3.13-slim")

    def test_image_that_runs_as_root(self):
        self.write("Dockerfile", f"FROM python@{DIGEST} AS a\nUSER app\nFROM python@{DIGEST}\nCMD x\n")
        self.assert_found(self.run_audit(code=0), "root-container", "check")
        self.write("Dockerfile", f"FROM python@{DIGEST}\nUSER app\nUSER root\n")
        self.assert_found(self.run_audit(code=1), "root-container", "fail")

    def test_user_set_in_an_earlier_stage_still_counts(self):
        self.write("Dockerfile", f"FROM python@{DIGEST} AS base\nUSER app\nFROM base\nCMD x\n")
        self.assert_clear(self.run_audit(code=0), "root-container")

    def test_install_without_hashes_is_a_lead(self):
        self.write("Dockerfile", f"FROM python@{DIGEST}\nRUN pip install \\\n    flask\nUSER app\n")
        self.assert_found(self.run_audit(code=0), "unhashed-install", "check", "flask")
        report = self.workflow("      - run: npm install\n", code=0)
        self.assert_found(report, "unhashed-install", "check", "npm install")

    def test_comment_inside_a_long_instruction_does_not_end_it(self):
        self.write("Dockerfile", f"FROM python@{DIGEST}\nRUN pip install \\\n# web\n    flask\nUSER app\n")
        self.assert_found(self.run_audit(code=0), "unhashed-install", "check", "flask")

    def test_installing_the_project_brings_its_packages_in_unchecked(self):
        report = self.workflow("      - run: pip install --no-cache-dir \".[postgres]\"\n", code=0)
        self.assert_found(report, "unhashed-install", "check", "postgres")

    def test_installing_the_project_itself_is_not_flagged(self):
        self.assert_clear(self.workflow("      - run: pip install --no-deps -e .\n", code=0), "unhashed-install")

    def test_uecs_passes_its_own_check(self):
        self.root = REPO
        self.run_audit(code=0)


class OutputTests(ScriptCase):
    script = "audit_ci_supply_chain.py"

    def plain(self, *args):
        return subprocess.run([sys.executable, str(REPO / "scripts" / self.script), str(self.root), *map(str, args)],
                              capture_output=True, text=True, encoding="utf-8", timeout=60)

    def test_summary_names_the_result_the_place_and_the_uecs_test(self):
        self.write("Dockerfile", "FROM python:3\nUSER app\n")
        result = self.plain()
        self.assertEqual(result.returncode, 1)
        for word in ("FAIL", "Dockerfile:1", "SEC-09"):
            self.assertIn(word, result.stdout)

    def test_pass_says_it_covers_only_these_rules(self):
        self.write("Dockerfile", f"FROM python@{DIGEST}\nUSER app\n")
        result = self.plain()
        self.assertEqual(result.returncode, 0)
        self.assertIn("only", result.stdout)

    def test_each_report_says_how_much_it_read(self):
        self.write("Dockerfile", "FROM scratch\nUSER app\n")
        self.write("a.py", "x = 1\n")
        self.write("README.md", "# X\n\nText.\n")
        for script, words in (("audit_ci_supply_chain.py", "1 workflow"), ("audit_db_and_network_static.py", "1 source"),
                              ("audit_spec_integrity.py", "1 Markdown")):
            with self.subTest(script=script):
                self.script = script
                self.assertIn(f"Read: {words}", self.plain().stdout)

    def test_same_lead_on_many_lines_takes_one_row(self):
        self.write(".github/workflows/ci.yml", "permissions: {}\njobs:\n  t:\n    steps:\n" + "      - run: npm install\n" * 3)
        result = self.plain()
        self.assertEqual(result.stdout.count("| CHECK |"), 1)
        self.assertIn("ci.yml:5, 6, 7", result.stdout)

    def test_json_file_and_summary_together(self):
        self.write("Dockerfile", "FROM python:3\nUSER app\n")
        out = self.root.parent / "report.json"
        result = self.plain("--json", out)
        self.assertIn("FAIL", result.stdout)
        self.assertEqual(json.loads(out.read_text(encoding="utf-8"))["result"], "FAIL")

    def test_missing_folder_is_an_error(self):
        self.root = self.root / "nowhere"
        result = self.plain()
        self.assertEqual(result.returncode, 2)
        self.assertIn("no such folder", result.stderr)

    def test_crash_is_reported_as_not_checked(self):
        """1 means a fault was found, so a crash must not end with Python's own exit code 1."""
        code = ("import sys; sys.path.insert(0, sys.argv.pop(1)); import audit_common\n"
                "def audit(*_): raise ZeroDivisionError\n"
                "sys.exit(audit_common.main('x', '', audit))")
        result = subprocess.run([sys.executable, "-c", code, str(REPO / "scripts"), str(self.root)],
                                capture_output=True, text=True, timeout=60)
        self.assertEqual(result.returncode, 2)
        self.assertIn("ZeroDivisionError", result.stderr)


if __name__ == "__main__":
    unittest.main()

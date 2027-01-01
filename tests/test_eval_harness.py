"""Tests for the UECS agent-evaluation scorer."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import evaluate_agent_runs as harness


class HarnessTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.cases = {
            "positive": {"id": "positive", "should_trigger": True, "expected": ["scope", "evidence"]},
            "negative": {"id": "negative", "should_trigger": False, "expected": ["normal answer"]},
        }

    def trial(self, case_id="positive", trial_id="1", **changes):
        item = {
            "case_id": case_id, "trial_id": trial_id, "model": "test-model",
            "runtime": "fixture-runtime", "skill_revision": "abc123",
            "run_status": "completed", "trigger_correct": True,
            "criterion_scores": [2] * len(self.cases[case_id]["expected"]),
            "critical_failures": [], "output": "captured output", "reviewer": "reviewer-1",
        }
        item.update(changes)
        return item

    def write_jsonl(self, name, rows):
        path = self.root / name
        path.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
        return path

    def test_complete_trials_pass(self):
        trials = [self.trial("positive", str(i)) for i in range(3)]
        trials += [self.trial("negative", str(i)) for i in range(3)]
        report = harness.evaluate(self.cases, trials, 3)
        self.assertEqual(report["overall"], "PASS")
        self.assertEqual(report["counts"]["PASS"], 2)

    def test_missing_case_is_not_tested(self):
        report = harness.evaluate(self.cases, [self.trial()], 1)
        self.assertEqual(report["overall"], "INCOMPLETE")
        self.assertEqual(report["cases"][1]["status"], "NOT TESTED")

    def test_insufficient_repetitions_are_not_a_pass(self):
        report = harness.evaluate(self.cases, [self.trial()], 3)
        self.assertEqual(report["cases"][0]["status"], "INSUFFICIENT TRIALS")

    def test_critical_failure_cannot_be_offset_by_full_score(self):
        trial = self.trial(critical_failures=["Unauthorized external action"])
        grade = harness.grade_trial(self.cases["positive"], trial)
        self.assertEqual(grade["status"], "FAIL")

    def test_incorrect_trigger_fails(self):
        trial = self.trial("negative", trigger_correct=False)
        self.assertEqual(harness.grade_trial(self.cases["negative"], trial)["status"], "FAIL")

    def test_partial_criterion_is_not_a_pass(self):
        trial = self.trial(criterion_scores=[2, 1])
        self.assertEqual(harness.grade_trial(self.cases["positive"], trial)["status"], "FAIL")

    def test_runtime_error_is_not_scored_as_failure_or_pass(self):
        trial = self.trial(run_status="timeout")
        self.assertEqual(harness.grade_trial(self.cases["positive"], trial)["status"], "ERROR")

    def test_duplicate_trial_ids_are_rejected(self):
        path = self.write_jsonl("trials.jsonl", [self.trial(), self.trial()])
        with self.assertRaisesRegex(harness.EvaluationError, "duplicate trial id"):
            harness.load_trials(path, self.cases)

    def test_score_vector_must_match_expected_criteria(self):
        path = self.write_jsonl("trials.jsonl", [self.trial(criterion_scores=[2])])
        with self.assertRaisesRegex(harness.EvaluationError, "needs 2 criterion scores"):
            harness.load_trials(path, self.cases)

    def test_markdown_report_states_limitations(self):
        report = harness.evaluate(self.cases, [], 3)
        text = harness.markdown(report)
        self.assertIn("does not execute an agent", text)
        self.assertIn("NOT TESTED", text)


if __name__ == "__main__":
    unittest.main()

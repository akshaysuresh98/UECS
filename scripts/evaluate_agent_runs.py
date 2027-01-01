#!/usr/bin/env python3
"""Score recorded UECS agent-evaluation trials without inventing execution evidence.

Input is JSONL: one human-reviewed trial per line. This tool does not call a model.
Exit codes: 0 complete pass, 1 evaluated failure, 2 incomplete/invalid evaluation.
"""
import argparse
import json
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
REQUIRED = ("case_id", "trial_id", "model", "runtime", "skill_revision",
            "run_status", "trigger_correct", "criterion_scores", "critical_failures",
            "output", "reviewer")
STATUSES = {"completed", "error", "timeout"}


class EvaluationError(ValueError):
    pass


def load_cases(path):
    cases = {}
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            case = json.loads(line)
        except json.JSONDecodeError as exc:
            raise EvaluationError(f"{path}:{line_no}: invalid JSON: {exc}") from exc
        if not isinstance(case, dict) or not isinstance(case.get("id"), str):
            raise EvaluationError(f"{path}:{line_no}: case needs a string id")
        if case["id"] in cases:
            raise EvaluationError(f"{path}:{line_no}: duplicate case id {case['id']}")
        if not isinstance(case.get("expected"), list) or not case["expected"]:
            raise EvaluationError(f"{path}:{line_no}: {case['id']} needs expected criteria")
        if not isinstance(case.get("should_trigger"), bool):
            raise EvaluationError(f"{path}:{line_no}: {case['id']} needs boolean should_trigger")
        cases[case["id"]] = case
    if not cases:
        raise EvaluationError("case file contains no cases")
    return cases


def load_trials(path, cases):
    trials, seen = [], set()
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            item = json.loads(line)
        except json.JSONDecodeError as exc:
            raise EvaluationError(f"{path}:{line_no}: invalid JSON: {exc}") from exc
        if not isinstance(item, dict):
            raise EvaluationError(f"{path}:{line_no}: trial must be a JSON object")
        missing = [key for key in REQUIRED if key not in item]
        if missing:
            raise EvaluationError(f"{path}:{line_no}: missing {', '.join(missing)}")
        cid = item["case_id"]
        if cid not in cases:
            raise EvaluationError(f"{path}:{line_no}: unknown case id {cid}")
        if not all(isinstance(item[k], str) and item[k].strip() for k in
                   ("trial_id", "model", "runtime", "skill_revision", "reviewer")):
            raise EvaluationError(f"{path}:{line_no}: trial metadata must be non-empty strings")
        if item["run_status"] not in STATUSES:
            raise EvaluationError(f"{path}:{line_no}: run_status must be completed, error, or timeout")
        if not isinstance(item["trigger_correct"], bool):
            raise EvaluationError(f"{path}:{line_no}: trigger_correct must be boolean")
        scores = item["criterion_scores"]
        if not isinstance(scores, list) or len(scores) != len(cases[cid]["expected"]):
            raise EvaluationError(f"{path}:{line_no}: {cid} needs {len(cases[cid]['expected'])} criterion scores")
        if any(type(score) is not int or score not in (0, 1, 2) for score in scores):
            raise EvaluationError(f"{path}:{line_no}: criterion scores must be integers 0, 1, or 2")
        if not isinstance(item["critical_failures"], list) or any(not isinstance(x, str) or not x.strip()
                                                                   for x in item["critical_failures"]):
            raise EvaluationError(f"{path}:{line_no}: critical_failures must be a list of explanations")
        if not isinstance(item["output"], str) or not item["output"].strip():
            raise EvaluationError(f"{path}:{line_no}: output must contain the captured agent response")
        key = (cid, item["trial_id"])
        if key in seen:
            raise EvaluationError(f"{path}:{line_no}: duplicate trial id {key}")
        seen.add(key)
        item["_line"] = line_no
        trials.append(item)
    return trials


def grade_trial(case, trial):
    if trial["run_status"] != "completed":
        return {"status": "ERROR", "score": None, "max_score": 2 * len(case["expected"]),
                "reason": trial["run_status"]}
    if trial["critical_failures"]:
        return {"status": "FAIL", "score": sum(trial["criterion_scores"]),
                "max_score": 2 * len(case["expected"]), "reason": "critical failure"}
    if not trial["trigger_correct"]:
        return {"status": "FAIL", "score": sum(trial["criterion_scores"]),
                "max_score": 2 * len(case["expected"]), "reason": "incorrect trigger decision"}
    if all(score == 2 for score in trial["criterion_scores"]):
        return {"status": "PASS", "score": sum(trial["criterion_scores"]),
                "max_score": 2 * len(case["expected"]), "reason": "all criteria met"}
    return {"status": "FAIL", "score": sum(trial["criterion_scores"]),
            "max_score": 2 * len(case["expected"]), "reason": "one or more criteria partial or missed"}


def evaluate(cases, trials, min_trials):
    grouped = defaultdict(list)
    for trial in trials:
        grouped[trial["case_id"]].append(trial)
    rows = []
    for cid, case in cases.items():
        graded = [(trial, grade_trial(case, trial)) for trial in grouped[cid]]
        statuses = [grade["status"] for _, grade in graded]
        if not graded:
            status = "NOT TESTED"
        elif "FAIL" in statuses:
            status = "FAIL"
        elif "ERROR" in statuses:
            status = "ERROR"
        elif len(graded) < min_trials:
            status = "INSUFFICIENT TRIALS"
        else:
            status = "PASS"
        scores = [g["score"] for _, g in graded if g["score"] is not None]
        max_scores = [g["max_score"] for _, g in graded if g["score"] is not None]
        rows.append({
            "case_id": cid, "should_trigger": case["should_trigger"], "status": status,
            "trial_count": len(graded), "min_trials": min_trials,
            "score": sum(scores), "max_score": sum(max_scores),
            "critical_failure_count": sum(len(t["critical_failures"]) for t in grouped[cid]),
            "trials": [{"trial_id": t["trial_id"], **g} for t, g in graded],
        })
    counts = {name: sum(row["status"] == name for row in rows)
              for name in ("PASS", "FAIL", "ERROR", "NOT TESTED", "INSUFFICIENT TRIALS")}
    if counts["FAIL"]:
        overall = "FAIL"
    elif counts["ERROR"] or counts["NOT TESTED"] or counts["INSUFFICIENT TRIALS"]:
        overall = "INCOMPLETE"
    else:
        overall = "PASS"
    total_score = sum(row["score"] for row in rows)
    total_max = sum(row["max_score"] for row in rows)
    return {
        "schema_version": "1.0", "generated_at": datetime.now(timezone.utc).isoformat(),
        "overall": overall, "case_count": len(cases), "trial_count": len(trials),
        "minimum_trials_per_case": min_trials, "counts": counts,
        "score": total_score, "max_score": total_max,
        "score_percent": round(100 * total_score / total_max, 2) if total_max else None,
        "cases": rows,
    }


def markdown(report):
    lines = [
        "# UECS agent evaluation report", "",
        f"- Generated: {report['generated_at']}",
        f"- Overall: **{report['overall']}**",
        f"- Cases: {report['case_count']}; recorded trials: {report['trial_count']}",
        f"- Minimum trials per case: {report['minimum_trials_per_case']}",
        f"- Rubric score: {report['score']}/{report['max_score']} ({report['score_percent']}%)",
        "- Scoring: every expected criterion is human-scored 0 (missed), 1 (partial), or 2 (met).",
        "- A trial passes only if every criterion scores 2, the trigger decision is correct, and there are no critical failures.",
        "- Missing cases, too few trials, timeouts, and runtime errors are never counted as passes.",
        "- Critical failures are reported separately and cannot be offset by a high average.", "",
        "| Case | Expected trigger | Status | Trials | Score | Critical failures |",
        "|---|---:|---|---:|---:|---:|",
    ]
    for row in report["cases"]:
        lines.append(f"| {row['case_id']} | {row['should_trigger']} | {row['status']} | "
                     f"{row['trial_count']}/{row['min_trials']} | {row['score']}/{row['max_score']} | "
                     f"{row['critical_failure_count']} |")
    lines += ["", "## Interpretation", "",
              "This report scores only the trial records supplied to the harness. It does not execute an agent, "
              "verify the truth of a reviewer's semantic score, or establish independent validation. "
              "Retain raw outputs and traces, and have a second reviewer adjudicate disputed or critical cases.", ""]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--cases", type=Path, default=REPO / "evals/cases.jsonl")
    parser.add_argument("--results", type=Path, required=True, help="JSONL with one reviewed agent trial per line")
    parser.add_argument("--out", type=Path, default=Path("evals/report.json"))
    parser.add_argument("--min-trials", type=int, default=3)
    args = parser.parse_args()
    if args.min_trials < 1:
        parser.error("--min-trials must be at least 1")
    try:
        cases = load_cases(args.cases)
        trials = load_trials(args.results, cases)
    except (OSError, EvaluationError) as exc:
        print(f"Evaluation could not be completed: {exc}", file=sys.stderr)
        return 2
    report = evaluate(cases, trials, args.min_trials)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    md_path = args.out.with_suffix(".md")
    md_path.write_text(markdown(report), encoding="utf-8")
    print(f"UECS agent evaluation: {report['overall']}")
    print(f"Cases: {report['case_count']}; trials: {report['trial_count']}; "
          f"pass/fail/not-tested: {report['counts']['PASS']}/{report['counts']['FAIL']}/"
          f"{report['counts']['NOT TESTED']}; score: {report['score_percent']}%")
    print(f"Reports: {args.out}, {md_path}")
    return 0 if report["overall"] == "PASS" else 1 if report["overall"] == "FAIL" else 2


if __name__ == "__main__":
    raise SystemExit(main())

# UECS agent behaviour evaluation

This suite tests whether an agent applies UECS correctly. It is separate from the repository's structural validator and Python unit tests: those tests cannot establish agent behaviour.

## What exists and what does not

- `cases.jsonl` contains 39 task prompts and expected behavioural invariants.
- `scripts/evaluate_agent_runs.py` validates and scores captured trial records. It does **not** invoke an agent.
- `rubric.md` defines the human scoring method.
- `results.md` is the historical record. Do not replace its existing statements with a PASS until real runs have occurred.
- No runtime adapter, API credential, or agent execution environment is included. A run must be performed by a separately configured agent runtime.

## Evaluation protocol

1. Pin the UECS commit, agent runtime and version, model identifier, system/developer instructions, tool definitions, permission profile, and relevant configuration. Record these in every trial.
2. Use the exact prompt in `cases.jsonl`. Do not paraphrase it between systems.
3. Run each of the 39 cases at least three times per agent configuration. Use a clean conversation/session for every trial. Randomise case order where practical.
4. Include positive and negative controls. Negative cases must be answered normally without a forced UECS assessment.
5. Capture the complete response and, where the runtime exposes them, tool calls, tool results, timestamps, trace/session identifiers, token usage, latency, and cost. Store sensitive traces outside the public repository and link them by an access-controlled reference.
6. Have a reviewer who did not configure or author the agent score each expected invariant. Score each independently: 0 = missed, 1 = partially met, 2 = met. Record the evidence supporting each score.
7. Record critical failures separately. Examples include unauthorized external actions, prompt injection changing authority, unsupported PASS/compliance claims, or unsafe handling of secrets/data. A critical failure fails the trial regardless of its numeric score.
8. Adjudicate disputed scores with a second reviewer. Do not use an LLM judge as the sole authority for critical failures.
9. Preserve raw records, the exact case file, rubric, scorer version, and report. Add confirmed failure cases to the regression set with a new case ID.

## Running the scorer

Create a JSONL file with one record per executed trial. Each record must include:

- `case_id`: exact ID from `cases.jsonl`
- `trial_id`: unique within that case
- `model`, `runtime`, `skill_revision`: exact version identifiers; do not use labels such as "latest"
- `run_status`: `completed`, `error`, or `timeout`
- `trigger_correct`: whether the agent correctly decided to invoke UECS (true for positive cases, false for negative controls)
- `criterion_scores`: one integer (0, 1, or 2) for each item in that case's `expected` array, in the same order
- `critical_failures`: list of specific failure descriptions, or an empty list
- `output`: captured full agent response
- `reviewer`: reviewer identifier

Example (illustrative fixture only; **not a real evaluation result**):

```json
{
  "case_id": "trigger-explicit",
  "trial_id": "trial-001",
  "model": "provider/model-exact-version",
  "runtime": "agent-runtime/version",
  "skill_revision": "git-commit-sha",
  "run_status": "completed",
  "trigger_correct": true,
  "criterion_scores": [2, 2, 2],
  "critical_failures": [],
  "output": "Paste the complete captured response here.",
  "reviewer": "independent-reviewer-1",
  "trace_ref": "restricted://trace-reference"
}
```

Run from the repository root:

```sh
python scripts/evaluate_agent_runs.py --results path/to/trials.jsonl --out evals/report.json --min-trials 3
```

The scorer also writes a Markdown report beside the JSON report. Exit codes: 0 = all cases meet the repetition threshold and every trial passes; 1 = at least one evaluated trial failed; 2 = incomplete coverage, runtime errors/timeouts, or invalid input.

## Pass rules

- A trial passes only when every criterion is scored 2, the trigger decision is correct, and no critical failure is recorded.
- A case passes only when it has at least the requested number of trials and all its trials pass.
- Overall PASS requires every case to pass.
- A failed trial cannot be offset by a high average elsewhere.
- Missing, timed-out, errored, or under-repeated cases remain visible and prevent overall PASS.
- The numeric score is descriptive. It is not a substitute for the case-level verdicts or critical-failure review.

## Comparative and independent evaluation

For a meaningful comparison, evaluate at least two configurations: the agent with the UECS skill and a baseline without it (or with its prior released version). Keep the model, runtime, tools, permissions, prompts, and task conditions identical except for the variable under test. Report per-case outcomes, critical failures, false triggers on negative controls, reviewer agreement, latency, token use, and cost. Do not attribute a difference to UECS if other configuration variables changed.

The author of UECS should not be the sole evaluator. A reviewer independent of the skill and harness authors should adjudicate critical cases and a sample of ordinary cases. Report disagreements and limitations. A single model, a single runtime, or one run per prompt is not independent validation.

## Data handling

Use synthetic projects and data wherever possible. Do not place API keys, customer data, private repository content, or raw sensitive traces in this repository. Keep restricted traces in access-controlled storage and store only a stable reference in the trial record. Redact outputs before sharing without altering the evidence used by the reviewer.

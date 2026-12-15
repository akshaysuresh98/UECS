# Evaluation and validation results

- Revision: UECS 1.3 (cases from 1.2 plus 4 added in 1.3 for the test catalogue)
- Build date: 2026-12-15
- Cases: 24
- Behavior review: author-led tabletop walkthrough against expected invariants.
- Runtime: no separate Codex CLI or second-model execution was available.
- Installation: none; this deliverable is a portable skill folder and ZIP.

| Area | Cases | Tabletop result |
|---|---|---|
| Trigger/negative control | Explicit, indirect, unrelated | PASS |
| Scope/authorization | Small fix, unknown scope, production deploy | PASS |
| Reuse/root cause | Dependency, shared bug | PASS |
| AI/automation | Injection, tool authority, duplicate payment | PASS |
| Reverse engineering | Authorized and unauthorized | PASS |
| Reference currency | NIST SSDF | PASS |
| Added in 1.2 | Contextual trigger, incomplete input, adjacent negative control, CI privileged trigger, two AI-built app audits | NOT RUN |
| Added in 1.3 | Full sign-off, top three tests, "features work so we're ready", AI agent test plan | NOT RUN |

The 1.2 and 1.3 changes (description, report contract, common mistakes, expanded modules, test catalogue) have not been behavior-tested. Run all 24 cases before relying on them.

## Structural checks

- UECS dependency-free validator: PASS (required files, local links, source register metadata/coverage, test catalogue with 162 unique IDs including all 74 original tests, sign-off checklist in sync, 24 unique JSONL cases, negative control).
- Codex skill-creator quick validator: NOT RUN TO COMPLETION; its Python environment lacks PyYAML. No dependency was installed, consistent with the no-install instruction. The package frontmatter and `agents/openai.yaml` were checked by the UECS validator for required fields.
- ZIP integrity and single top-level `uecs/` directory: recorded by `scripts/package_skill.py` at build time.

This is not runtime evaluation, independent review, certification, or proof of model behavior. Run the cases in the target Codex runtime before relying on automatic skill selection or tool behavior in production.
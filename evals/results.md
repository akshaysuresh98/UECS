# Evaluation and validation results

- Revision: UECS 1.2 (cases from 1.1 plus 4 added in 1.2)
- Build date: 2026-12-15
- Cases: 20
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

The 1.2 wording changes (description, report contract, common mistakes, expanded modules) have not been behavior-tested. Run all 20 cases before relying on them.

## Structural checks

- UECS dependency-free validator: PASS (required files, local links, source register metadata/coverage, 20 unique JSONL cases, negative control).
- Codex skill-creator quick validator: NOT RUN TO COMPLETION; its Python environment lacks PyYAML. No dependency was installed, consistent with the no-install instruction. The package frontmatter and `agents/openai.yaml` were checked by the UECS validator for required fields.
- ZIP integrity and single top-level `uecs/` directory: recorded by `scripts/package_skill.py` at build time.

This is not runtime evaluation, independent review, certification, or proof of model behavior. Run the cases in the target Codex runtime before relying on automatic skill selection or tool behavior in production.
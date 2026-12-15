# Assessment method

## Scope and authorization

Record system/artifact, version and environment, users, outcome, constraints, data sensitivity, integrations, autonomy, reversibility, and permitted actions. Separate in-scope from out-of-scope. Do not infer permission to inspect a repository, account, production environment, device, or service. If unclear, ask a focused question or use public/user-provided material only.

## Risk profile

| Profile | Typical context | Minimum posture |
|---|---|---|
| Prototype | Learning, disposable data, limited exposure | State limits, safe data, core checks |
| Internal or MVP | Controlled users, bounded impact | Requirements, access control, core tests, error handling, backup where needed |
| Production | Real users/data, public exposure, material workflow | Security/privacy, observability, recovery, release controls, performance and operations |
| High impact/autonomous | Sensitive decisions, consequential actions, high autonomy | Enhanced threat model, strict permissions, human oversight, auditability, adversarial tests, incident/rollback plans |

Actual impact determines risk, not the project label.

## Evidence and status

Observed means directly seen in an authorized system. Documented means stated by an authoritative source. Reproduced means independently repeated with conditions recorded. Inferred means plausible but not verified. Unknown means evidence is insufficient. Not tested means deliberately or practically unexamined.

- **PASS:** requirement met and evidence recorded.
- **FAIL:** requirement not met.
- **BLOCKED:** permission, dependency, or prerequisite prevents assessment.
- **N/A:** genuinely not applicable, with reason.

No discovered issue is not evidence for PASS.

Close every report with one or two lines on what was skipped or not checked and any risk the reader must know.

## Findings and gates

Record ID, component, evidence, impact, likelihood, priority, recommendation, owner if known, and status.

| Priority | Meaning | Response |
|---|---|---|
| P0 Critical | Immediate severe harm, compromise, loss, or uncontrolled action | Stop affected operation; contain and remediate |
| P1 High | Material security, correctness, privacy, reliability, or business risk | Resolve before production unless an accountable owner accepts a documented exception |
| P2 Moderate | Meaningful weakness with bounded impact | Plan remediation |
| P3 Low | Minor/low-impact improvement | Backlog when proportionate |

Do not invent owners, SLAs, likelihood, or risk acceptance.

## Sources

Prefer current primary sources: binding policy, standards, specifications, vendor docs, maintainer guidance, and official advisories. Record title, URL, version/date, access date, status, applicability, verification method, and limitation. Distinguish finals from drafts, living docs, provider-specific guidance, and project-reported claims. Cross-check high-impact advice and translate it into observable checks. The register is a starting audit; verify the exact version for each project.

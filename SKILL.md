---
name: uecs
description: Apply a risk-based engineering standard to assess, design, build, test, secure, deploy, and investigate software systems, AI agents, automations, infrastructure, and developer tools.
metadata:
  version: "1.1"
---

# UECS — Ultimate Engineering Checks Standard

Use UECS for engineering assessments, production readiness, system design, implementation quality, security/reliability reviews, test and deployment planning, AI-agent or automation reviews, and authorized reverse engineering.

UECS is a decision method, not a mandate to add tools, documents, dependencies, or ceremony. Match the checks to the requested outcome and system risk.

## Operating rules

- Establish target, outcome, constraints, risk, and permitted actions before acting.
- A generic request does not authorize access to a repository, account, environment, service, device, or live system.
- When authorized, inspect relevant paths and conventions. Check callers, tests, configuration, and side effects.
- Reuse existing capabilities, platform features, standard library, and installed dependencies before adding code or packages.
- Fix the demonstrated root cause. Keep changes narrow but complete, including affected callers and regression checks.
- Preserve trust-boundary validation, data-loss safeguards, security, accessibility, and explicit requirements.
- Separate observed, documented, reproduced, inferred, unknown, and untested.
- Scale checks to exposure, sensitivity, autonomy, impact, and reversibility.
- Do not claim a check passed without evidence. Use PASS, FAIL, BLOCKED, or N/A with a reason.
- Stop when authorization, target, data handling, or production impact is unclear. Ask one focused question or limit work to safe evidence.

## Workflow

1. Inspect authorized materials and establish scope.
2. Discover user needs, behavior, architecture, dependencies, risks, and constraints.
3. Research primary references and verify version/date.
4. Map components, data flows, trust boundaries, external actions, and failures.
5. Define observable acceptance criteria and proportionate checks.
6. Implement the smallest complete change when requested and authorized.
7. Validate expected, boundary, negative, and failure behavior appropriate to risk.
8. Assess release, rollback, monitoring, ownership, and recovery when in scope.
9. Report evidence, priorities, limitations, and skipped checks.

## Load the relevant module

- Always start with [assessment method](references/assessment-method.md).
- Use [universal checks](references/universal-engineering.md) for product, design, data, UX, accessibility, cost, and maintainability.
- Use [security](references/security.md) for threat modeling, privacy, application, supply chain, and release security.
- Use [reliability, testing, and deployment](references/reliability-testing-deployment.md) for verification, resilience, operations, release, and recovery.
- Use [AI and agents](references/ai-agents.md) for models, prompts, retrieval, memory, tools, and autonomy.
- Use [automation workflows](references/automation-workflows.md) for integrations, scheduled jobs, and business workflows.
- Use [reverse engineering](references/reverse-engineering.md) only for authorized discovery and compatibility work.
- Consult the [source register](references/source-register.md); recheck volatile docs for decisions that depend on current behavior.
- Use relevant [templates](templates/) when helpful; do not create every template for every task.

## Expected result

For assessments, state scope and result, evidence-backed findings, check statuses, unknowns, next actions, and limits. For implementation, explain what changed, why, what verification ran, and material limitations. Do not imply every stage or check was performed.

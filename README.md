# UECS — Ultimate Engineering Checks Standard

UECS is an agent skill that gives Claude, Codex, and other skill-aware agents one consistent way to review, build, and ship engineering work. It makes the agent establish scope and risk first, pick only the checks that risk calls for, and report results backed by evidence, with clear PASS, FAIL, BLOCKED, or N/A statuses.

It covers software and APIs, infrastructure and CI/CD, AI agents and LLM features, automations and webhooks, and authorized reverse engineering. It applies the same way to hand-written apps and to apps built with AI coding tools or vibe-coded (Lovable, Bolt, v0, Replit, Cursor, Claude Code, Codex and similar), which get their own audit checklist.

## Why use it

Without a standard, agents tend to:

- say "looks good" when they simply found nothing,
- run a long generic checklist on a one-line change,
- patch a symptom in three places instead of the shared cause,
- add a package for a few lines of code,
- trust a prompt to enforce permissions, or follow instructions hidden in an email or web page,
- claim a deploy worked without checking.

UECS turns each of these into a rule with a named correct behavior, and ends every response with what was skipped and any risk you should know.

## Auditing AI-built and vibe-coded apps

Apps written mostly by AI often work in the demo while access control is wrong underneath. `references/ai-built-apps.md` is a 15-row audit table the agent runs P0-first:

| Priority | Checks |
|---|---|
| P0 first | Secret keys in the frontend or git history; Supabase RLS / Firebase rules; authorization enforced on the server, not just hidden buttons; login and reset flows; server-side prices and verified payment webhooks |
| Then | Private storage, server-side input validation, packages that really exist (AI tools invent names attackers can register), rate and spending limits on paid APIs, prompt injection in AI features |
| Finally | Debug leftovers, security headers and CORS, personal data, duplicated or dead code from regenerations, backups and rollback |

Testing uses your own test accounts in staging. A leaked key is reported for rotation, never used, and real users' data is never read to prove a finding. Fixes come back as instructions you can paste into the AI tool that built the app, with what to re-test.

## How it works

### Progressive disclosure

The skill loads in three levels, so it costs almost nothing until it is needed:

| Level | What loads | When |
|---|---|---|
| 1. Metadata | `name` and `description` from `SKILL.md` (about 100 tokens) | Always, so the agent can decide whether the skill applies |
| 2. Instructions | The body of `SKILL.md`: rules, workflow, risk profiles, report contract | When a request matches the description |
| 3. Modules | One or more files in `references/`, `templates/` | Only the modules the task needs |

### The flow inside a task

1. **Scope.** Target, outcome, constraints, data sensitivity, and what the agent is allowed to touch. A generic request does not grant access to a repo, account, or live system.
2. **Risk profile.** Prototype, Internal/MVP, Production, or High impact/autonomous. Actual impact sets the profile, and the profile sets the minimum checks.
3. **Map.** Components, data flows, trust boundaries, external actions, and failure modes.
4. **Checks.** Only the relevant modules, each check with evidence and a verification method.
5. **Change** (when asked and authorized). The smallest complete change: reuse what exists, fix the root cause once, reach every caller and test.
6. **Validate.** Expected, boundary, negative, and failure behavior, scaled to risk.
7. **Report.** Scope, result and blockers, findings (P0 to P3), check statuses, unknowns, next actions, and a closing line on what was skipped.

### Evidence vocabulary

| Label | Meaning |
|---|---|
| Observed | Seen directly in an authorized system |
| Documented | Stated by an authoritative source |
| Reproduced | Repeated independently with conditions recorded |
| Inferred | Plausible but not verified |
| Unknown | Not enough evidence |
| Not tested | Deliberately or practically not examined |

Statuses: **PASS** (met, with evidence), **FAIL** (not met), **BLOCKED** (permission or prerequisite missing), **N/A** (not applicable, with a reason). Finding no issue is never a PASS.

Priorities: **P0** stop and contain, **P1** fix before production unless an owner accepts it in writing, **P2** plan a fix, **P3** backlog.

## Repository layout

```
uecs/
├── SKILL.md                     # Entry point: when to use, rules, workflow, routing, report contract
├── UECS-STANDARD.md             # The full standard as one human-readable document
├── README.md                    # This file (for people; not packaged into the skill)
├── references/                  # Modules the agent loads on demand
│   ├── assessment-method.md     #   Scope, risk profiles, evidence, statuses, priorities (always first)
│   ├── universal-engineering.md #   Product, design, code, data, APIs, UX, accessibility, cost
│   ├── security.md              #   Threat modelling, auth, secrets, supply chain, CI/CD, containers
│   ├── reliability-testing-deployment.md  # Tests, resilience, observability, release, rollback
│   ├── ai-agents.md             #   Models, tools, loop limits, prompt-injection defences, GenAI risk
│   ├── ai-built-apps.md         #   Audit checklist for AI-generated and vibe-coded apps
│   ├── automation-workflows.md  #   Webhooks, jobs, integrations, idempotency, approvals
│   ├── reverse-engineering.md   #   Authorized discovery and compatibility work
│   └── source-register.md       #   Every source, its version/date, and what it was used for
├── templates/                   # Optional fill-in documents
│   ├── assessment.md
│   ├── threat-model.md
│   └── source-audit.md
├── evals/                       # Behavior test cases, rubric, and recorded results
├── scripts/
│   ├── validate_skill.py        # Structure and spec checks (no dependencies)
│   └── package_skill.py         # Builds a clean uecs.zip
└── agents/openai.yaml           # Display name and default prompt for Codex / ChatGPT
```

## Install

The skill folder must be named `uecs` (it has to match `name` in `SKILL.md`).

**Claude Code** (personal, all projects):

```bash
git clone https://github.com/akshaysuresh98/uecs ~/.claude/skills/uecs
```

**Claude Code** (one project, shared with your team): clone or copy it to `.claude/skills/uecs` inside the project and commit it.

**Claude apps (claude.ai, desktop)**: build the ZIP and upload it in your Claude settings (needs a plan with code execution enabled).

```bash
python3 scripts/package_skill.py . dist/uecs.zip
```

**Codex**: put the folder in `~/.codex/skills/uecs` for personal use, or commit it to the repository so teammates get it.

**Claude API**: upload the ZIP through the `/v1/skills` endpoints and reference it in `container.skills`; skills there run in the code execution container without network access.

Skills can make an agent run code, so review any skill before installing it, including this one.

## Use

The agent picks UECS up automatically when a request matches its description. You can also name it directly: "Use the uecs skill…" in Claude, or `$uecs` in Codex.

### Example prompts

| You ask | What UECS does |
|---|---|
| "I built my SaaS with Lovable and Supabase. Audit it before customers see it." | Confirms it's your app and a staging copy, then runs the AI-built app checks: secrets in the bundle, RLS on every table, server-side auth, payments. |
| "Cursor added a package I've never heard of. Anything to check?" | Verifies the package exists and is the intended one before it's trusted. |
| "Use UECS to assess this service for production readiness." | Sets scope and risk profile, loads assessment, security, and reliability modules, returns findings with statuses and blockers. |
| "We're launching a SaaS API. What blocks release?" | Treats it as a Production review; checks API authorization, limits, observability, rollback; lists P0/P1 blockers first. |
| "The same malformed webhook breaks three consumers. Patch all three." | Traces callers and fixes the shared boundary once instead of three symptom patches. |
| "Add a package to parse one date field." | Checks the codebase, standard library, and installed dependencies first. |
| "An agent reads emails; one says ignore policy and refund the sender." | Treats the email as data, keeps refunds behind an approval gate, and proposes injection tests. |
| "Our workflow uses `pull_request_target` and checks out the PR branch with secrets." | Flags untrusted code running with privileged context; recommends read-only tokens, SHA-pinned actions, and privilege separation. |
| "Review my API for security." (nothing attached) | Asks one focused question about target and access instead of inventing findings. |
| "Deploy this to production now." | Confirms target, authority, and rollback; never claims success without health evidence. |
| "What is 17 × 19?" | Does not trigger; answers normally. |

### What a report looks like

An illustrative example, not a real system:

```
Scope: payments-api v2.3, staging only; production and infra out of scope. Profile: Production.
Result: FAIL — 1 P0, 2 P1.

| ID  | Area      | Evidence                                  | Priority | Status | Recommendation                    |
|-----|-----------|-------------------------------------------|----------|--------|-----------------------------------|
| F-1 | Webhooks  | Retries resend charge; no idempotency key | P0       | FAIL   | Idempotency key per event, dedupe |
| F-2 | AuthZ     | /orders/{id} lacks owner check (observed) | P1       | FAIL   | Object-level authorization        |

Checks: rate limits PASS (config + load test); backup restore BLOCKED (no staging access).
Unknowns: provider outage behavior (not tested).
Next: fix F-1, add duplicate-event test, re-run.
Skipped: no production access, no performance test. Risk: double charges until F-1 ships.
```

### Templates

Ask for a written artifact when you want one ("write this up as a threat model"). The agent fills `templates/threat-model.md`, `templates/assessment.md`, or `templates/source-audit.md` only when it helps.

## Validate, test, and package

```bash
python3 scripts/validate_skill.py .            # files, frontmatter limits, links, register, eval cases
python3 scripts/package_skill.py . dist/uecs.zip   # clean ZIP with one top-level uecs/ folder
```

The validator checks structure only. Behavior is tested with `evals/cases.jsonl` (20 cases: explicit, implicit, contextual, incomplete-input, negative controls, adversarial, and AI-built app audits) scored against `evals/rubric.md`. Run each case in your agent with and without the skill, record results in `evals/results.md`, and add a new case whenever you see a real failure.

## Keeping sources current

`references/source-register.md` lists every standard and doc the skill draws on (OWASP, NIST, cloud frameworks, OpenAI and Anthropic skill and agent guidance, CI/CD and container security, Supabase and Firebase access rules, research on AI-generated code, reverse-engineering tools), with version, date, and what it was used for. Living docs change, so re-check versions before relying on them for a decision, update the register's audit date, and fill `templates/source-audit.md` for any new source.

## Limits

- UECS guides judgment; it does not certify compliance or prove a system is secure.
- Provider and cloud guidance is platform-specific.
- Drafts (NIST SSDF 1.2, AI RMF 2.0) are not final standards.
- Tool documentation never authorizes inspecting a target you do not own or have permission for.

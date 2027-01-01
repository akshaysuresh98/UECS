# UECS — Universal Engineering Checks Standard

UECS is an agent skill that gives Claude, Codex, and other skill-aware agents one consistent way to review, build, and ship engineering work. It makes the agent establish scope and risk first, pick only the checks that risk calls for, and report results backed by evidence, with clear PASS, FAIL, BLOCKED, NOT TESTED, or N/A statuses.

It covers software, SaaS, and APIs, infrastructure and CI/CD, AI agents, LLM features, and MCP servers, automations and webhooks, and authorized reverse engineering. It applies the same way to hand-written apps and to apps built with AI coding tools or vibe-coded (Lovable, Bolt, v0, Replit, Cursor, Claude Code, Codex and similar), which get their own audit checklist.

The idea behind it: no software is production-ready just because its features work. UECS checks functionality, security, performance, reliability, cost, user experience, data integrity, operations, AI behaviour, abuse, recovery, and launch readiness, and gives you a sign-off checklist to prove it.

## Why use it

Without a standard, agents tend to:

- say "looks good" when they simply found nothing,
- run a long generic checklist on a one-line change,
- patch a symptom in three places instead of the shared cause,
- add a package for a few lines of code,
- trust a prompt to enforce permissions, or follow instructions hidden in an email or web page,
- claim a deploy worked without checking.

UECS turns each of these into a rule with a named correct behavior, and ends every response with what was skipped and any risk you should know.

## The test catalogue

UECS has 269 tests in thirteen categories. 74 are from the original UECS list; 195 were added to fill gaps found by checking current standards and what large software companies review before a launch (ISO/IEC 25010:2023, the OWASP lists for web, API, AI, agent, MCP, pipeline, and automated abuse risks, WCAG 2.2, NIST, Microsoft and CISA secure-development practice, Google and AWS launch reviews, and OpenAI, Anthropic, and xAI evaluation guidance). Added tests are marked "(added)" so you can tell them apart.

| # | Category | Tests | Examples of what was added |
|---|---|---|---|
| 1 | Core engineering | 27 | Smoke, contract, concurrency, idempotency, bug bash, beta, backward compatibility |
| 2 | Security | 45 | Rate limiting, payment integrity, tenant isolation, SSO, file upload, build pipeline, source code reading, server-side fetches, look-alike names |
| 3 | Performance and reliability | 23 | Breakpoint, Core Web Vitals, image optimisation, failover, overload, retry storms, poison messages |
| 4 | Infrastructure and operations | 27 | Data files left in git, graceful shutdown, rollback, canary releases, access review, bad configuration files, ransomware recovery |
| 5 | UX and accessibility | 13 | Loading and error states, forms, consent and dark patterns, public site check, structured data and AI search |
| 6 | Data and database | 20 | Customers kept apart over shared connections, late workers, reconciliation with payment providers, deletion everywhere, privacy impact, A/B test validity |
| 7 | AI and agentic systems | 43 | Approvals that cover one action once, lost answers, jailbreaks, runaway loops, sandbox escape, MCP servers, agent identity, agents in CI, stop and undo |
| 8 | Financial and architectural | 15 | Spending limits that hold under load, unit economics, cost anomaly alerts, billing accuracy, design review |
| 9 | Reverse engineering and forensics | 12 | SBOM, signed release artifacts, forensic readiness, mobile package analysis |
| 10 | Compliance, governance, and release | 16 | Legal compliance (DPDP, GDPR, PCI DSS), contact rules by country, breach notice deadlines, AI inventory, README check, sign-off |
| 11 | Abuse, fraud, and user safety | 15 | Fake accounts, account takeover, SMS pumping, card testing, harassment, child safety |
| 12 | Launch readiness | 9 | Go/no-go rule, rehearsal, live settings check, off-switch drill, post-launch watch |
| 13 | Specification and design | 4 | Choices that work together, replacing working code only for a reason, whole documents, where each step runs |

Every test lists what it proves, how to run it, what counts as pass evidence, and which risk profile requires it. Not every project needs every test: a prototype needs a handful, a payments product in production needs most of them.

Start with `references/test-catalogue.md`. For a release, fill in `templates/signoff-checklist.md`, which lists all 269 tests with columns for status, evidence, and owner. To see which tests answer an item in a list such as the OWASP Top 10, and what UECS leaves out, open `references/coverage-map.md`.

### Before you launch

`references/tests-launch.md` starts with a stop-ship list. Do not launch while any of these is true:

- a secret key is exposed, or one user can reach another user's data, also over shared database connections,
- paid access is granted without a verified payment,
- untrusted content can make the AI act, or an agent runs without limits,
- a legal duty is not met, or a vulnerability known to be under attack is reachable,
- no restore or rollback has been tried, or paid calls have no cap,
- nobody is on watch, a risky feature has no off-switch, or a required test has no evidence or ran on a stand-in,
- an action needs approval that nobody has given on the live screen, or the repository holds a data file that nobody has opened.

It also shows which tests belong at which gate, from design to the week after launch, so the work does not pile up in launch week.

### The top tests, step by step

These checks catch the failures that hurt fastest, so they have full procedures in `references/tests-security.md`, and in `references/tests-ai-agents.md` for MCP:

- **Leaked API keys (SEC-08):** find secret keys in the frontend bundle, repo history, mobile builds, and logs; check which framework prefixes ship to the browser; rotate before anything else.
- **Rate limiting (SEC-12):** burst-test login, sign-up, OTP, password reset, and paid API endpoints; confirm 429 responses with no side effect, and spend caps at providers.
- **Fake payments (SEC-13):** confirm access is granted only after server-side verification (Stripe webhook signatures, Razorpay HMAC checks), and test tampered prices, forged success calls, replayed webhooks, and races.
- **MCP servers (AI-29):** accept only tokens issued for your server, never pass a client's token on, authorize every call for the user behind it, and treat tool descriptions and results as untrusted.

## Auditing AI-built and vibe-coded apps

Apps written mostly by AI often work in the demo while access control is wrong underneath. `references/ai-built-apps.md` is a 15-row audit table the agent runs P0-first:

| Priority | Checks |
|---|---|
| P0 first | Secret keys in the frontend or git history; Supabase RLS / Firebase rules; authorization enforced on the server, not just hidden buttons; login and reset flows; server-side prices and verified payment webhooks |
| Then | Private storage, server-side input validation, packages that really exist (AI tools invent names attackers can register), rate and spending limits on paid APIs, prompt injection in AI features |
| Finally | Debug leftovers, security headers and CORS, personal data, duplicated or dead code from regenerations, backups and rollback |

Testing uses your own test accounts in staging. A leaked key is reported for rotation, never used, and real users' data is never read to prove a finding. Fixes come back as instructions you can paste into the AI tool that built the app, with what to re-test.

## Reading the code, not just testing it

Tests and scanners find known mistakes. The worst problems often sit between two functions that each look fine. When the agent has the source, `references/code-reading.md` (test SEC-42) tells it to:

1. map every way into the app and the line that checks each one,
2. follow the risky paths to the end and note what nobody checks,
3. compare the code with what the README, privacy policy, and sales page promise,
4. use scanners such as Semgrep and Trivy for breadth, knowing what each one cannot see,
5. try to prove each finding wrong before reporting it,
6. search for the same mistake in the rest of the code.

## Checking a plan before it is built

A mistake in a plan costs an afternoon before the code exists and a month after. Three reviewer guides in `agents/` each do one narrow job:

- **`redteam-spec-reviewer.md`** attacks a PRD, spec, or AI-written plan, and ends with the decisions that only the owner can make.
- **`repo-spec-reconciler.md`** compares a plan with the code that already works, so that nobody rebuilds a working part without a reason.
- **`adversarial-qa-breaker.md`** writes only tests that try to break the result: two customers at once, repeated approvals, late workers, lost answers.

## Audit scripts

Six scripts find the mechanical faults. They only read, need nothing but Python 3.11 or newer, and never run the code that they check.

```bash
python3 scripts/audit_spec_integrity.py ../my-app             # broken references, cut-off tables, numbers that disagree
python3 scripts/validate_standard.py                       # UECS catalogue IDs, counts, checklist, and local links
python3 scripts/audit_repo_topology.py ../my-app              # unrelated branches, copied packages, data files in git, tests left out
python3 scripts/audit_db_and_network_static.py ../my-app      # settings that leak between customers, unverified connections, unsafe calls
python3 scripts/audit_ci_supply_chain.py ../my-app            # unpinned actions and images, outside code with repository rights
python3 scripts/audit_licenses.py ../my-app                   # packages whose licence is not allowed or not known
```

Each prints a short table; add `--json report.json` for a file that a program can read. Exit code 0 means no certain fault, 1 means a fault, and 2 means that it could not check, which is never a pass. FAIL is a fault. CHECK is a lead for a person to trace.

A clean run passes the rules in that script and nothing else. The scripts read the usual layouts of YAML and JavaScript, not every one that is possible, and they do not know what your product is meant to forbid.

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

Statuses: **PASS** (met, with evidence), **FAIL** (not met), **BLOCKED** (permission or prerequisite missing), **NOT TESTED** (required but not run), **N/A** (not applicable, with a reason). Finding no issue is never a PASS.

Priorities: **P0** stop and contain, **P1** fix before production unless an owner accepts it in writing, **P2** plan a fix, **P3** backlog.

## Repository layout

```
uecs/
├── SKILL.md                     # Entry point: when to use, rules, workflow, routing, report contract
├── UECS-STANDARD.md             # The full standard as one human-readable document
├── LICENSE                      # MIT
├── README.md                    # This file (for people; not packaged into the skill)
├── SECURITY.md                  # How to report a security problem (not packaged)
├── references/                  # Modules the agent loads on demand
│   ├── assessment-method.md     #   Scope, risk profiles, evidence, statuses, priorities (always first)
│   ├── universal-engineering.md #   Product, design, code, data, APIs, UX, accessibility, cost
│   ├── security.md              #   Threat modelling, auth, secrets, supply chain, CI/CD, containers
│   ├── reliability-testing-deployment.md  # Tests, resilience, observability, release, rollback
│   ├── ai-agents.md             #   Models, tools, loop limits, prompt-injection defences, GenAI risk
│   ├── ai-built-apps.md         #   Audit checklist for AI-generated and vibe-coded apps
│   ├── code-reading.md          #   Reading source code, using scanners, proving findings, finding repeats
│   ├── automation-workflows.md  #   Webhooks, jobs, integrations, idempotency, approvals
│   ├── reverse-engineering.md   #   Authorized discovery and compatibility work
│   ├── test-catalogue.md        #   Index of all 264 tests and how to use them
│   ├── tests-*.md               #   One file per category: steps, pass evidence, when required
│   ├── steps-*.md               #   Longer steps: tenancy and workers, fetching and parsing, approvals and spending
│   ├── coverage-map.md          #   Which tests answer OWASP, CISA, ISO 25010 and others; what is not covered
│   └── source-register.md       #   Every source, its version/date, and what it was used for
├── templates/                   # Optional fill-in documents
│   ├── assessment.md
│   ├── threat-model.md
│   ├── source-audit.md
│   └── signoff-checklist.md     #   All 269 tests with status, evidence, owner (generated)
├── evals/                       # Behavior test cases, rubric, and recorded results
├── scripts/                     # Python standard library only
│   ├── validate_standard.py     #   Checks UECS catalogue IDs, counts, generated checklist, and local links
│   ├── build_signoff.py         #   Rebuilds the sign-off checklist from the test files
│   ├── package_skill.py         #   Builds a clean uecs.zip
│   ├── audit_*.py               #   Five read-only checks to run on a project, and their shared part
│   └── check_sources.py         #   Opens every link in the source register; flags an old audit
├── tests/                       # Tests for the scripts (not packaged)
├── .github/                     # CI, weekly source check, Dependabot (not packaged)
└── agents/                      # Three reviewer guides, and openai.yaml (name and default prompt for Codex / ChatGPT)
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

**Codex**: put the folder in `~/.agents/skills/uecs` for personal use, or commit it to `.agents/skills/uecs` in a repository so teammates get it.

**Claude API**: upload the ZIP through the `/v1/skills` endpoints and reference it in `container.skills`; skills there run in the code execution container without network access.

Skills can make an agent run code, so review any skill before installing it, including this one. To report a security problem in UECS, see [SECURITY.md](SECURITY.md).

## Use

The agent picks UECS up automatically when a request matches its description. You can also name it directly: "Use the uecs skill…" in Claude, or `$uecs` in Codex.

### Example prompts

| You ask | What UECS does |
|---|---|
| "I built my SaaS with Lovable and Supabase. Audit it before customers see it." | Confirms it's your app and a staging copy, then runs the AI-built app checks: secrets in the bundle, RLS on every table, server-side auth, payments. |
| "Give me the full UECS sign-off for our app before launch." | Sets the risk profile, fills the sign-off checklist with every required test, and marks each PASS, FAIL, BLOCKED, NOT TESTED, or N/A with evidence. |
| "Here is the spec an AI wrote for our rebuild. Find the holes before we start." | Attacks the plan section by section, checks that everything it cites exists, compares it with the current code, and ends with the decisions you need to make. |
| "We launch on Friday. What could stop us?" | Works through the stop-ship list first, then the launch tests that fit your risk profile, and asks who makes the go/no-go decision. |
| "Anyone can sign up and gets free credits. How will people abuse it?" | Lists the abuse cases that apply, tests them with your own accounts, and suggests limits and a cap on losses. |
| "We're building an MCP server for customers. What should we test?" | Follows the 12-step MCP procedure: tokens, per-user authorization, arguments, scopes, logs, and untrusted results. |
| "Check my app for leaked API keys, rate limits, and fake payments." | Runs the three detailed procedures in the security tests and reports what it could prove. |
| "Cursor added a package I've never heard of. Anything to check?" | Verifies the package exists and is the intended one before it's trusted. |
| "Semgrep and Trivy came back clean, so our code is secure, right?" | Says what those scans cover and what they cannot see, then reads the paths where a missing check would hurt most. |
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

Ask for a written artifact when you want one ("write this up as a threat model"). The agent fills `templates/threat-model.md`, `templates/assessment.md`, `templates/source-audit.md`, or `templates/signoff-checklist.md` only when it helps.

## Validate, test, and package

```bash
python3 scripts/build_signoff.py               # rebuild the sign-off checklist after editing any tests-*.md
python3 scripts/build_signoff.py --profile mvp # print a checklist with only the tests that profile can require
python3 scripts/validate_skill.py .            # files, frontmatter, links, headings, counts, test IDs, sources, evals
python3 -m unittest discover -s tests          # tests for the scripts themselves
python3 scripts/package_skill.py . dist/uecs.zip   # ZIP with one top-level uecs/ folder; same bytes on any computer
python3 scripts/check_sources.py               # needs internet: opens every cited link, flags an old audit
```

On Windows, type `python` instead of `python3`. Everything uses the Python standard library (3.11 or newer).

The validator reads the skill as data and never runs code from the folder it checks. It fails on a malformed or missing test row, a number in the documents that no longer matches the catalogue, a mention of a test that does not exist, a broken link or heading, or a source without a link. CI validates, tests, packages, and audits the skill with its own scripts on Linux and Windows for every pull request, and checks the sources every week.

Behavior is tested with `evals/cases.jsonl` (39 cases: explicit, implicit, contextual, incomplete-input, negative controls, adversarial, AI-built app audits, code reading, launch, abuse, and MCP) scored against `evals/rubric.md`. Run each case in your agent with and without the skill, record results in `evals/results.md`, and add a new case whenever you see a real failure.

## Keeping sources current

`references/source-register.md` lists every standard and doc the skill draws on (OWASP, NIST, cloud frameworks, OpenAI and Anthropic skill and agent guidance, CI/CD and container security, Supabase and Firebase access rules, research on AI-generated code, reverse-engineering tools), with version, date, and what it was used for. Living docs change, so re-check versions before relying on them for a decision, update the register's audit date, and fill `templates/source-audit.md` for any new source. The weekly check fails when a link is dead or the last audit is over 90 days old. It cannot tell whether a version number is still right; a person has to read the page.

## Limits

- UECS guides judgment; it does not certify compliance or prove a system is secure.
- It does not cover embedded, medical, automotive, aviation, industrial control, or blockchain software. `references/coverage-map.md` names the standards for those.
- Legal entries (GDPR, DPDP, EU AI Act, and others) are prompts to check, not legal advice.
- Provider and cloud guidance is platform-specific.
- Drafts (NIST SSDF 1.2, AI RMF 2.0) are not final standards.
- Tool documentation never authorizes inspecting a target you do not own or have permission for.

## Credits

Version 1.6 learned from four public audit skills: [vibe-security](https://github.com/raroque/vibe-security-skill) by Chris Raroque, [Trail of Bits skills](https://github.com/trailofbits/skills), [slopsec](https://github.com/lachydotmcg/slopsec) by Lachy, and [vibe-check](https://github.com/benavlabs/vibe-check) by Benav Labs. UECS restates their ideas in its own words and contains none of their text or code. The source register says what each one contributed. They do not endorse UECS.

## License

UECS is open source under the [MIT License](LICENSE). You can use, change, and share it, including in commercial work, as long as you keep the copyright and license notice. It comes with no warranty.

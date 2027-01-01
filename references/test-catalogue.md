# UECS test catalogue

The full set of UECS tests, in thirteen categories. Use it for a full sign-off, or to pick the tests a change or audit needs. Each category file lists every test with what it proves, how to run it, what counts as pass evidence, and when it is required.

UECS principle: no software is production-ready just because its features work. It is validated across functionality, security, performance, reliability, cost, user experience, data integrity, operations, AI behaviour (where applicable), resistance to abuse, and recovery.

## Categories

| # | Category | File | Tests |
|---|---|---|---|
| 1 | Core engineering | [tests-core.md](tests-core.md) | CORE-01 to CORE-27 |
| 2 | Security | [tests-security.md](tests-security.md) | SEC-01 to SEC-45, plus detailed steps for leaked keys, rate limits, fake payments |
| 3 | Performance and reliability | [tests-performance-reliability.md](tests-performance-reliability.md) | PERF-01 to PERF-23 |
| 4 | Infrastructure and operations | [tests-infrastructure-operations.md](tests-infrastructure-operations.md) | OPS-01 to OPS-27 |
| 5 | User experience and accessibility | [tests-ux-accessibility.md](tests-ux-accessibility.md) | UX-01 to UX-13 |
| 6 | Data and database | [tests-data.md](tests-data.md) | DATA-01 to DATA-20 |
| 7 | AI and agentic systems | [tests-ai-agents.md](tests-ai-agents.md) | AI-01 to AI-43, plus detailed steps for MCP servers and durable execution, context provenance, knowledge graphs, coding-agent workspaces, and multimodal alignment |
| 8 | Financial and architectural | [tests-cost-architecture.md](tests-cost-architecture.md) | COST-01 to COST-15 |
| 9 | Reverse engineering and forensics | [tests-reverse-engineering.md](tests-reverse-engineering.md) | RE-01 to RE-12 |
| 10 | Compliance, governance, and release | [tests-governance-release.md](tests-governance-release.md) | GOV-01 to GOV-16 |
| 11 | Abuse, fraud, and user safety | [tests-abuse-safety.md](tests-abuse-safety.md) | ABUSE-01 to ABUSE-15 |
| 12 | Launch readiness | [tests-launch.md](tests-launch.md) | LAUNCH-01 to LAUNCH-09, plus the stop-ship list and launch gates |
| 13 | Specification and design | [tests-spec-and-docs.md](tests-spec-and-docs.md) | ARCH-01 to ARCH-04 |

Categories 1 to 9 hold the 74 tests of the original UECS list. Tests marked **(added)** fill gaps found by comparing that list with published standards and with what large software companies check before a launch. Categories 10 to 13 are new. The [coverage map](coverage-map.md) shows which tests answer each item in those lists, and what UECS leaves out.

Three guides hold longer steps: [customers, workers, and deletion](steps-data-tenancy.md), [outside addresses and parsing](steps-ssrf-parsing.md), and [approvals and spending](steps-approvals-billing.md).

## How to read the Required column

The lowest risk profile at which the test is required. Profiles are defined in the [assessment method](assessment-method.md).

| Value | Meaning |
|---|---|
| All | Every profile, including Prototype |
| MVP+ | Internal/MVP, Production, High impact |
| Prod+ | Production and High impact |
| High | High impact/autonomous only |
| `... if <condition>` | Only when the condition holds; otherwise N/A with that reason |

Below the required profile a test is optional. Running it is fine; skipping it needs no reason.

## How to use

1. Set the risk profile and scope first. If something is about to launch, clear the [stop-ship list](tests-launch.md#stop-ship-list) before anything else.
2. For a full sign-off, run `python3 scripts/build_signoff.py --profile mvp` (or `prototype`, `production`, `high`). It prints the checklist with only the rows that profile can require. Without Python, copy [the full checklist](../templates/signoff-checklist.md) and delete the other rows. Give every test a status: PASS with evidence, FAIL, BLOCKED with what is missing, NOT TESTED, or N/A with the reason.
3. For a single change or a focused review, open only the categories the change touches and run the required tests there.
4. Run tests that can harm data, money, or availability (load, stress, chaos, penetration, abuse, restore) only in an authorized environment, never against production unless the owner has approved the exact test and window.
5. A required test with no result is not a PASS. Mark it NOT TESTED and list it with the unknowns.
6. Release only when every required test is PASS or N/A, or an accountable owner has accepted the failure in writing ([GOV-09](tests-governance-release.md)). Nobody can accept items 1 to 6 of the stop-ship list.

## Top tests for any app that has users, payments, or paid APIs

Run these first. Each has step-by-step instructions in [tests-security.md](tests-security.md#detailed-steps-for-the-top-tests).

| Test | Why first |
|---|---|
| SEC-08 Secrets management, including leaked API keys | A leaked secret key lets anyone spend your money or read every user's data |
| SEC-12 Rate limiting and anti-automation | Without limits, one script can run up SMS, email, and AI bills or guess passwords |
| SEC-13 Payment and money-flow integrity (fake payments) | Trusting the browser's "payment succeeded" lets anyone get paid features free |
| SEC-04 Authorisation | One missing server check exposes every user's records |

If you offer or connect MCP servers, add AI-29, which has its own [step-by-step procedure](tests-ai-agents.md#ai-29-mcp-servers-and-connectors). For resumable workflows, derived context, knowledge graphs, coding agents or multimodal retrieval, apply AI-39 through AI-43 when their applicability conditions hold. If anyone can sign up, add ABUSE-01, ABUSE-02, and ABUSE-14. If customers share a database, add DATA-18. If agents need approval to act, add AI-36.

## Audit scripts

Five scripts find the mechanical part of some tests. Each needs only Python 3.11 or newer, changes nothing, and never runs the code that it reads.

| Script | Looks at | Helps with |
|---|---|---|
| `audit_spec_integrity.py` | Broken links and section numbers, cut-off tables, placeholders, and numbers that disagree between documents | ARCH-03, GOV-04 |
| `audit_repo_topology.py` | Branches with no shared history, copied packages, data files, tests left out of CI, and version differences | OPS-25, OPS-26, CORE-26, OPS-15 |
| `audit_db_and_network_static.py` | Settings that stay on a shared connection, unverified connections, unsafe calls, and fetches of supplied addresses | DATA-17, DATA-18, SEC-15, SEC-43 |
| `audit_ci_supply_chain.py` | Actions and images that are not pinned, outside code or text with repository rights, and token rights | SEC-09, SEC-31, SEC-32 |
| `audit_licenses.py` | The licence of every package that ships | GOV-03 |

From the skill folder, run `python3 scripts/<name> <project folder>`. Add `--json <file>` for a report that a program can read.

- **Exit code 0** means no certain fault, **1** means at least one, and **2** means that it could not check. Never report 2 as a pass.
- **FAIL** lines are certain faults. **CHECK** lines are leads: trace each one before it goes in a report ([how](code-reading.md#step-6-try-to-prove-each-finding-wrong)).
- Read out what the script read and its "Not checked" list with the result. The licence script leaves out optional extras unless you name them with `--extra`. A pass covers only the rules in that script, so the test it helps with stays NOT TESTED until the other steps are done.
- To accept a line in the code scan, end it with `uecs-ok:` and the reason. Reviewed data files and licence exceptions go in a JSON file, described at the top of each script.

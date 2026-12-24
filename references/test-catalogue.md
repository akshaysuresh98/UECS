# UECS test catalogue

The full set of UECS tests, in twelve categories. Use it for a full sign-off, or to pick the tests a change or audit needs. Each category file lists every test with what it proves, how to run it, what counts as pass evidence, and when it is required.

UECS principle: no software is production-ready just because its features work. It is validated across functionality, security, performance, reliability, cost, user experience, data integrity, operations, AI behaviour (where applicable), resistance to abuse, and recovery.

## Categories

| # | Category | File | Tests |
|---|---|---|---|
| 1 | Core engineering | [tests-core.md](tests-core.md) | CORE-01 to CORE-27 |
| 2 | Security | [tests-security.md](tests-security.md) | SEC-01 to SEC-42, plus detailed steps for leaked keys, rate limits, fake payments |
| 3 | Performance and reliability | [tests-performance-reliability.md](tests-performance-reliability.md) | PERF-01 to PERF-23 |
| 4 | Infrastructure and operations | [tests-infrastructure-operations.md](tests-infrastructure-operations.md) | OPS-01 to OPS-24 |
| 5 | User experience and accessibility | [tests-ux-accessibility.md](tests-ux-accessibility.md) | UX-01 to UX-13 |
| 6 | Data and database | [tests-data.md](tests-data.md) | DATA-01 to DATA-16 |
| 7 | AI and agentic systems | [tests-ai-agents.md](tests-ai-agents.md) | AI-01 to AI-35, plus detailed steps for MCP servers |
| 8 | Financial and architectural | [tests-cost-architecture.md](tests-cost-architecture.md) | COST-01 to COST-14 |
| 9 | Reverse engineering and forensics | [tests-reverse-engineering.md](tests-reverse-engineering.md) | RE-01 to RE-12 |
| 10 | Compliance, governance, and release | [tests-governance-release.md](tests-governance-release.md) | GOV-01 to GOV-15 |
| 11 | Abuse, fraud, and user safety | [tests-abuse-safety.md](tests-abuse-safety.md) | ABUSE-01 to ABUSE-15 |
| 12 | Launch readiness | [tests-launch.md](tests-launch.md) | LAUNCH-01 to LAUNCH-09, plus the stop-ship list and launch gates |

Categories 1 to 9 hold the 74 tests of the original UECS list. Tests marked **(added)** fill gaps found by comparing that list with published standards and with what large software companies check before a launch. Categories 10 to 12 are new. The [coverage map](coverage-map.md) shows which tests answer each item in those lists, and what UECS leaves out.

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

If you offer or connect MCP servers, add AI-29, which has its own [step-by-step procedure](tests-ai-agents.md#ai-29-mcp-servers-and-connectors). If anyone can sign up, add ABUSE-01, ABUSE-02, and ABUSE-14.

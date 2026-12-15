# UECS test catalogue

The full set of UECS tests, in ten categories. Use it for a full sign-off, or to pick the tests a change or audit needs. Each category file lists every test with what it proves, how to run it, what counts as pass evidence, and when it is required.

UECS principle: no software is production-ready just because its features work. It is validated across functionality, security, performance, reliability, cost, user experience, data integrity, operations, AI behaviour (where applicable), and recovery.

## Categories

| # | Category | File | Tests |
|---|---|---|---|
| 1 | Core engineering | [tests-core.md](tests-core.md) | CORE-01 to CORE-21 |
| 2 | Security | [tests-security.md](tests-security.md) | SEC-01 to SEC-23, plus detailed steps for leaked keys, rate limits, fake payments |
| 3 | Performance and reliability | [tests-performance-reliability.md](tests-performance-reliability.md) | PERF-01 to PERF-17 |
| 4 | Infrastructure and operations | [tests-infrastructure-operations.md](tests-infrastructure-operations.md) | OPS-01 to OPS-19 |
| 5 | User experience and accessibility | [tests-ux-accessibility.md](tests-ux-accessibility.md) | UX-01 to UX-11 |
| 6 | Data and database | [tests-data.md](tests-data.md) | DATA-01 to DATA-13 |
| 7 | AI and agentic systems | [tests-ai-agents.md](tests-ai-agents.md) | AI-01 to AI-25 |
| 8 | Financial and architectural | [tests-cost-architecture.md](tests-cost-architecture.md) | COST-01 to COST-12 |
| 9 | Reverse engineering and forensics | [tests-reverse-engineering.md](tests-reverse-engineering.md) | RE-01 to RE-12 |
| 10 | Compliance, governance, and release | [tests-governance-release.md](tests-governance-release.md) | GOV-01 to GOV-09 |

The first 74 tests in categories 1 to 9 are the original UECS list. Tests marked **(added)** fill gaps found by comparing that list with ISO/IEC 25010:2023, OWASP Top 10:2025, OWASP WSTG, OWASP API Top 10, WCAG 2.2, Google SRE practice, and AI evaluation guidance from OpenAI, Anthropic, and xAI. Category 10 is new.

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

1. Set the risk profile and scope first.
2. For a full sign-off, copy [the sign-off checklist](../templates/signoff-checklist.md) and give every test a status: PASS with evidence, FAIL, BLOCKED with what is missing, or N/A with the reason.
3. For a single change or a focused review, open only the categories the change touches and run the required tests there.
4. Run tests that can harm data, money, or availability (load, stress, chaos, penetration, abuse, restore) only in an authorized environment, never against production unless the owner has approved the exact test and window.
5. A required test with no result is not a PASS. Report it as Not tested in the unknowns section.
6. Release only when every required test is PASS or N/A, or an accountable owner has accepted the failure in writing ([GOV-09](tests-governance-release.md)).

## Top tests for any app that has users, payments, or paid APIs

Run these first. Each has step-by-step instructions in [tests-security.md](tests-security.md#detailed-steps-for-the-top-tests).

| Test | Why first |
|---|---|
| SEC-08 Secrets management, including leaked API keys | A leaked secret key lets anyone spend your money or read every user's data |
| SEC-12 Rate limiting and anti-automation | Without limits, one script can run up SMS, email, and AI bills or guess passwords |
| SEC-13 Payment and money-flow integrity (fake payments) | Trusting the browser's "payment succeeded" lets anyone get paid features free |
| SEC-04 Authorisation | One missing server check exposes every user's records |

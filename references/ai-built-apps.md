# Auditing AI-built and vibe-coded apps

Use for any app whose code was largely written by an AI tool (Lovable, Bolt, v0, Replit Agent, Cursor, Claude Code, Codex, Copilot, and similar), or by someone who could not review every line. Treat the code as unverified input, not trusted output: it often works in the demo while authorization, data access, and secrets are wrong.

## Contents

- Before you start
- Audit order (P0 checks first)
- Check table
- How to test without causing harm
- Report

## Before you start

- Confirm the app is the user's own (or they have written permission), which environment to test (prefer staging or a copy), and whether you may use test accounts. Never probe production data you were not authorized to touch.
- Inventory the stack: frontend framework, backend (custom server, serverless functions, or BaaS such as Supabase/Firebase), auth provider, database, storage, payment provider, AI/LLM APIs, hosting.
- Note how it was built (tool, prompts, how much was reviewed). Iterated AI edits tend to accumulate issues, so many regenerations raise the risk profile.
- Default profile: Production if real users, payments, or personal data are involved, whatever the project calls itself.

## Audit order

Run the P0 rows first; they are the failures that most often expose every user's data at once. For the three checks people most often ask about, use the step-by-step procedures in the security tests: [leaked API keys (SEC-08)](tests-security.md#sec-08-leaked-api-keys-and-secrets), [rate limiting (SEC-12)](tests-security.md#sec-12-rate-limiting), and [fake payments (SEC-13)](tests-security.md#sec-13-fake-payments). If you have the source, then read it with [reading the code](code-reading.md), because the table finds known mistakes and reading finds the rest. For a full release sign-off rather than an audit, continue with the [test catalogue](test-catalogue.md) and the [stop-ship list](tests-launch.md#stop-ship-list).

## Check table

| # | Area | What to check | How to verify | Usual priority if failed |
|---|---|---|---|---|
| A1 | Secrets in client code | No secret keys (service-role/secret DB keys, `sk_live_` payment keys, LLM API keys, private keys) in the frontend bundle, `.env` files committed, or git history. Publishable keys (Supabase anon/publishable, Stripe `pk_`) are meant to be public. | Search the repo and built bundle for `service_role`, `sk_live`, `rk_live`, `SECRET`, `PRIVATE_KEY`, `API_KEY`; inspect page source and network calls; scan git history with a secret scanner. | P0 |
| A2 | Database access rules (BaaS) | Supabase: RLS enabled on every table and view exposed through the Data API, join and log tables included, with policies tied to the caller (e.g. `auth.uid() = user_id`); a policy of `true`, or one that only asks whether someone is signed in, is no protection; users cannot change fields such as role, credits, or plan on their own row (keep those in a table they cannot write to); `security definer` functions set `search_path`, check ownership inside, and grant `execute` only where needed; new tables not auto-exposed. Firebase: no `allow read, write: if true` or root `".read": true`/`".write": true`; access scoped to the owner; each Firestore subcollection has its own rule, because a parent's rule does not carry down. Convex: every public function checks who is calling and what they own; the rest are marked internal. | Dashboard/advisor review; query each table from a browser console with only the public key while signed out and as a second test user. | P0 |
| A3 | Server-side authorization | Every sensitive action, server functions and route handlers included (read another user's record, delete, refund, change role, admin pages) is checked on the server, per object, not only hidden in the UI. | Call endpoints directly (curl/Playwright) as a different test user and as signed-out; change IDs in requests (IDOR). List the routes from the code, with the line that checks each. | P0/P1 |
| A4 | Authentication | Sign-up, login, password reset, email verification, session expiry, and logout work as intended; no hard-coded or default admin accounts; no auth bypass flags left on; no built-in fallback such as `JWT_SECRET ?? "dev"`. | Walk the flows with test accounts; search for `isAdmin`, `bypass`, `TODO auth`, hard-coded emails. | P0/P1 |
| A5 | Storage | Buckets holding user files are private and served with signed URLs, not public with guessable paths; upload rules keep each user to their own folder. | List bucket policies; try fetching another test user's file URL. | P1 |
| A6 | Input handling | Validation on the server at every trust boundary; parameterized queries; no `eval`/`dangerouslySetInnerHTML`/raw HTML from user input; no request body saved to the database whole; file upload type and size limits. | Read handlers; send malformed, oversized, and script-bearing input in staging. | P1 |
| A7 | Dependencies | Every package actually exists and is the intended one (AI tools invent plausible package names that attackers can register); lockfile committed; no known-vulnerable versions; unused packages removed. | Check each dependency on the registry (age, maintainer, downloads); run the ecosystem's audit (`npm audit`, `pip-audit`); compare against what the code imports. | P1 (P0 if a malicious package is found) |
| A8 | Payments and money flows | Prices, totals, and entitlements computed on the server; payment webhooks verify signatures and are idempotent; test vs live keys separated. | Tamper with client-side price/quantity in staging; replay a webhook; check signature verification code. | P0/P1 |
| A9 | Abuse and cost limits | Rate limits on auth, sign-up, email/SMS sending, and any endpoint that calls a paid API (especially LLM calls); spending caps set at providers. If sign-up is open, also run the [abuse tests](tests-abuse-safety.md). | Review middleware/provider settings; check provider budget alerts. | P1 |
| A10 | AI features inside the app | User text and retrieved content cannot change system instructions or reach tools with more authority than the user; model output is validated before it is rendered or acted on; LLM keys stay server-side. Load [AI and agents](ai-agents.md). | Prompt-injection test inputs in staging; inspect where model output flows. | P1 |
| A11 | Transport and headers | HTTPS everywhere; CORS not `*` for credentialed APIs; security headers such as `Content-Security-Policy`, `Strict-Transport-Security`, `X-Frame-Options` or `frame-ancestors`. | DevTools → Network → response headers on the document; CORS preflight test. | P2 |
| A12 | Debug and leftovers | Debug mode, verbose stack traces, test routes, seed/admin scripts, sample data, and open admin panels are off or removed in production. | Trigger an error; open `/docs`, `/graphql`, and a script's `.map` file; scan routes and config; search for `debug`, `test`, `seed`. | P1/P2 |
| A13 | Personal data | Only needed personal data is collected; logs and analytics exclude secrets and personal data; deletion works. | Review schema, logs, analytics events. | P1/P2 |
| A14 | Code health | The code a person will maintain: dead or duplicated code from regenerations, conflicting implementations of the same feature, missing error handling that loses data, no tests on money/auth logic. Load [universal checks](universal-engineering.md). | Read the main flows end to end; look for parallel versions of one feature. | P2/P3 |
| A15 | Deploy and recovery | Environments separated; secrets in the host's secret store; backups exist and a restore has been tried; someone can roll back. Load [reliability, testing, deployment](reliability-testing-deployment.md). | Check host settings and backup configuration. | P1/P2 |

## How to test without causing harm

- Use staging or a copy, test accounts you create, and synthetic data. Do not read or change real users' data to prove a finding: show that access is possible with your own test records.
- Stop and report as soon as a P0 is confirmed (for example, exposed secret key or open table). Recommend rotating any exposed key; do not use it.
- Record each finding with the evidence label (Observed, Reproduced, Inferred) from the [assessment method](assessment-method.md).

## Report

Use the report contract in `SKILL.md`. Lead with P0 rows, what an attacker could do in one sentence, and the one-line fix for each (for example "enable RLS on `profiles` and add an owner policy; rotate the leaked service-role key"). Where the user built the app with an AI tool, give fixes they can paste back into that tool as a precise instruction, and say what to re-test afterwards.

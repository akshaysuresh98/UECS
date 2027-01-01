# 12. Launch readiness tests (added category)

Is the release ready to meet real users, and are the people ready to run it? Earlier categories test the product. These test the launch itself: the plan, the rehearsal, the live settings, the off-switches, and the first days. All tests here are added. Required values are explained in the [test catalogue](test-catalogue.md).

| ID | Test | Proves | How to run | Pass evidence | Required |
|---|---|---|---|---|---|
| LAUNCH-01 | Launch plan and go/no-go rule (added) | Everyone knows what is launching, when, who decides, and what would stop it | Write one page: scope, date, audience, owner, dependencies, stop-ship rules, rollback trigger, and who says go; ask each owner (engineering, security, support, legal, marketing) for a written yes or no | The page, with each owner's dated answer | MVP+ |
| LAUNCH-02 | Launch rehearsal (added) | The real steps work in the real order, done by the people who will do them | Run the whole launch in staging from the written steps, including one step that fails and a rollback; time each step and rewrite any that were unclear | Rehearsal log with timings and changes made | Prod+ |
| LAUNCH-03 | Live configuration check (added) | Production is set up for real users, not for testing | On production, check live keys and webhooks, email sender, prices and tax, legal pages, analytics, and consent; confirm test accounts, sample data, and debug mode are gone; make one real purchase and refund it | Signed checklist; purchase and refund records | Prod+; All if the app takes money |
| LAUNCH-04 | Launch traffic and quota readiness (added) | The first wave of users does not hit a hidden limit | Estimate launch traffic and test well above it (PERF-03); list every quota (cloud, database connections, email, SMS, AI tokens, payments, maps) and raise the low ones early; prepare a waiting list, a queue, or a feature to switch off | Quota table with headroom; load result at launch level | Prod+ |
| LAUNCH-05 | Off-switch drill (added) | Any risky feature can be turned off in minutes, without a new release | In staging, turn off sign-ups, payments, outgoing messages, each AI agent, and each new feature in turn; confirm the rest still works; time it; check the switch works when the main system is down | Time to off for each switch; who can use it | Prod+; MVP+ if agents act or you pay per use |
| LAUNCH-06 | Launch staffing and communication readiness (added) | Someone able to fix problems is watching, and users and staff know what is happening | Write the rota for launch day and the week after; pause unrelated changes; prepare support answers, the status page, known issues, and messages for a delay, an outage, and a rollback | Rota; prepared messages; support team briefed | Prod+ |
| LAUNCH-07 | App store and marketplace review readiness (added) | The store approves the app on time, and the listing is honest | Check the current store rules on privacy labels, permissions, payments, account deletion, AI, and user content; give reviewers a working test account; submit early and use a staged release | Approved build; privacy labels match RE-04 results | Prod+ if you publish in a store or marketplace |
| LAUNCH-08 | Data and service cutover testing (added) | Moving from the old system to the new one loses nothing and can be reversed | Practise the cutover on a copy; run both systems side by side and compare results; agree the point of no return; check redirects, DNS timing, and email routing; keep the old system readable | Count and value comparison; time taken; tested way back | Prod+ if replacing a live system |
| LAUNCH-09 | Post-launch watch and review (added) | Problems in the first hours and days are caught, and lessons change the next launch | Compare errors, speed, sign-ups, payments, cost, abuse, and support messages with limits set beforehand at 1 hour, 24 hours, and 7 days; then hold a short review | Three dated checks; review with actions and owners | Prod+ |

## Stop-ship list

Do not launch while any of these is true. The list applies as soon as real users, real money, or real personal data are involved, whatever the project is called.

| # | Stop if | Tests |
|---|---|---|
| 1 | A secret key is exposed in the app, repository, or logs and has not been replaced | SEC-08 |
| 2 | One user or customer can see or change another's data, or nobody has tested it over the shared database connections that production uses | SEC-04, SEC-23, DATA-18 |
| 3 | Paid access is granted without a verified payment | SEC-13 |
| 4 | Untrusted content can make the AI take an action, or an agent runs without limits | AI-03, AI-10, AI-21 |
| 5 | A legal duty that applies on day one is not met | GOV-02 |
| 6 | A vulnerability known to be under attack can be reached | SEC-01 |
| 7 | No restore has been tried, or there is no way to roll back | OPS-04, OPS-10 |
| 8 | Anyone can trigger unlimited paid calls (AI, SMS, email, compute) | SEC-12, COST-09 |
| 9 | Nobody is on watch, or a risky feature has no off-switch | LAUNCH-05, LAUNCH-06 |
| 10 | A test the risk profile requires has no evidence, or its evidence comes from a stand-in database or a run that left tests out | GOV-09, CORE-03, CORE-26 |
| 11 | An action needs a person's approval, and nobody has given one through the live screen | AI-36 |
| 12 | The repository holds a database, archive, or data export that nobody has opened and checked | OPS-26 |

Items 1 to 6 cannot be accepted as a risk: fix them, or ship with that feature switched off. For items 7 to 12, only the accountable owner can accept the risk, in writing, with a fix date.

## When to run which tests

Problems are cheapest to fix early, so do not leave everything for launch week. Pass each gate before starting the next, and use the tests that apply to your risk profile.

| Gate | Question | Tests to have passed |
|---|---|---|
| 1. Design agreed | Should we build it, and what could go wrong? | ARCH-01 to ARCH-04, CORE-07, COST-14, SEC-11, DATA-14, GOV-02, GOV-07, GOV-11, GOV-13, and a first list of abuse cases (SEC-10) |
| 2. Built | Does each change meet the bar? | CORE-02, CORE-03, CORE-05, CORE-09, CORE-20, SEC-08, SEC-09, SEC-15, SEC-19, DATA-03, DATA-17, AI-01, GOV-15, OPS-25, OPS-26 |
| 3. Feature complete | Does the whole product work for real people, and resist misuse? | CORE-01, CORE-04, CORE-22, CORE-23, UX-01, UX-02, SEC-03, SEC-04, SEC-13, SEC-24, SEC-43, DATA-18, AI-36, AI-37, [abuse tests](tests-abuse-safety.md) |
| 4. Release candidate | Does it survive attack, load, and failure? | SEC-02, SEC-12, SEC-33, PERF-01 to PERF-03, PERF-18, PERF-23, OPS-04, OPS-10, OPS-21, OPS-27, COST-15, AI-03, AI-13, AI-29 |
| 5. Launch week | Are we ready to run it? | LAUNCH-01 to LAUNCH-08, OPS-07, OPS-08, OPS-16, OPS-20, UX-12, UX-13, GOV-08, GOV-10 |
| 6. Launch day | Go or no-go? | The stop-ship list, CORE-08, GOV-09, then a staged release (OPS-11) |
| 7. After launch | Is it really working? | LAUNCH-09, OPS-09, ABUSE-14, SEC-34, and SEC-38 for every security fix |

At gate 1, a plan that replaces working code needs the four items in ARCH-02 before anyone builds it.

A small internal tool can pass gates 1 to 6 in an afternoon. The order still holds.

# Evaluation and validation results

- Revision: UECS 2.0
- Date: 2026-12-28
- Behavior cases: 39 (34 from version 1.6, plus 5 added in 2.0)

## Behavior cases

**None of these cases has been run in a real agent yet.** The PASS marks below come from an author-led tabletop walkthrough of an earlier version: a person compared the text with the expected answers. Versions 1.4 to 2.0 changed the description, the routing table, or the test catalogue, so run all 39 cases before relying on automatic skill selection or on how an agent behaves with this skill.

| Area | Cases | Result |
|---|---|---|
| Trigger and negative control | Explicit, indirect, unrelated | Tabletop PASS, earlier version |
| Scope and authorization | Small fix, unknown scope, production deploy | Tabletop PASS, earlier version |
| Reuse and root cause | Dependency, shared bug | Tabletop PASS, earlier version |
| AI and automation | Injection, tool authority, duplicate payment | Tabletop PASS, earlier version |
| Reverse engineering | Authorized and unauthorized | Tabletop PASS, earlier version |
| Reference currency | NIST SSDF | Tabletop PASS, earlier version |
| Added in 1.2 | Contextual trigger, incomplete input, adjacent negative control, CI privileged trigger, two AI-built app audits | NOT RUN |
| Added in 1.3 | Full sign-off, top three tests, "features work so we're ready", AI agent test plan | NOT RUN |
| Added in 1.4 | Launch gate, open sign-up abuse, MCP server review, exploited vulnerability with EU customers, negative control for launch copy | NOT RUN |
| Added in 1.5 | Marketing site: AI search and image weight | NOT RUN |
| Added in 1.6 | Clean scans, reading code for hidden rules, checking a finding and its repeats, AI agent in CI | NOT RUN |
| Added in 2.0 | Plan review, plan against working code, customers behind a pooler, approval without a screen, script that could not check | NOT RUN |

## Field run, 2026-12-24

An agent (Claude) followed version 1.5 to audit one private codebase, on a local copy, with the Internal/MVP profile. This is one run by the same agent that edited the skill, told by name to use it, with no run without the skill to compare against. It says nothing about whether the skill triggers by itself, or how other agents behave.

What the run showed about UECS, and what changed because of it:

| Seen in the run | Change in 1.5 |
|---|---|
| A required test that nobody ran had no status of its own, though two files asked for one | NOT TESTED is now a status, and a half-run test is split instead of called "partial" |
| The profile was unclear for a product that is built but not live | Name today's profile and the next release's, and say when each finding must be fixed |
| Nothing said to read an earlier audit first, so old and new findings would have been mixed | Label findings New or Known; do not carry an old PASS forward |
| Cutting the 243-row checklist to one profile was handwork | `build_signoff.py --profile mvp` prints it |
| A skipped test had never been able to run, and the health check only asked for a list of skipped tests | CORE-26 now asks for each to run once |
| Three problems were found by reading the code, not by a step: work that carries on after the caller leaves, an agent able to give its own approval, and erased data returning on a repeated request | Added to AI-29 and DATA-09 |

Version 1.6 answers the last row with a method for reading code (SEC-42), learned from four public audit skills.

### Second run, with the code-reading guide

A separate session followed the 1.6 guide on the same version of the same codebase. It wrote its leads down before it opened the first run's report.

| Measure | First run (1.5) | Second run (1.6 guide) |
|---|---|---|
| Problems confirmed | 13 | 22, each by making it happen |
| Found by this run only | 6 | 15 |
| False alarms | Not recorded | 1 of 24 leads |

The second run found six of the first run's 13 again, and part of a seventh. Three of those six prove little, because questions in the guide were written from them. It missed the other six: slow text handling, a test that never ran, a comparison that was too loose, a running cost, setup commands that fail, and a problem it noticed but did not write down.

Most new problems came from the questions in step 3. Comparing the code with its promises found nothing new, but showed which findings broke one.

So the two ways of working find different things, and neither replaces the other. This is one codebase, read by the same kind of agent that wrote the guide, and the effort spent on the two runs was not matched. CORE-11, already in 1.5, asks for null, negative, and wrong-type input, and would have found two of the 15 if it had been run in full.

| Seen in the run | Change in 1.6 |
|---|---|
| Two missed problems had no question that leads to them | Step 3 asks how long outside input can keep the code busy, and whether a check looks at the whole value |
| The text "false" and a null turned a safe default into a yes | Added to step 3 and CORE-11 |
| A failed request kept half its changes, but only in the production setup | Step 3 asks about failing halfway, and step 6 says to prove findings in that setup |
| One approval let a much larger run through | Step 3 asks whether the yes covers this much |
| One shared function sat behind many ways in, so one missing check there reached them all | Step 1 says to read it first |
| A problem was seen, not written down, and lost | Step 2 says to write each lead down |
| Opening the earlier report first would have shown what to look for | Leads first, then the earlier report |

## Trial of the 2.0 scripts, 2026-12-28

The five audit scripts ran on a local copy of one private codebase, in two states: as it stood when an outside audit listed nine faults, and as it is today. The person who wrote the scripts also read the results.

| Measure | Result |
|---|---|
| Earlier faults that a script pointed at | 5 of 9. The other four need a person to follow the written tests or read the code |
| Certain faults reported on today's code | 5 at first. Two were wrong, as the table below says. The scripts now report 4 |
| Leads for a person to check on today's code | 43, many of them the same lead on several lines |

The scripts are a quick first look. They see files, settings, and history. They do not see what the code trusts, or how much work one caller can cause.

| Seen in the trial | Change in 2.0 |
|---|---|
| A section of another document was reported as missing from this one | A version number or file name in front of the word "section" is now understood |
| The same lead on 16 lines filled the report | One row for each file, with all its line numbers |
| A licence run passed although it had left out the optional packages | Each run says how many packages it read, names the extras it left out, and takes `--extra` |
| Some faults were written in ways that the scripts did not read | They now see risky connection defaults, tests taken out of a list, packaged code kept in the repository, and an install of the project that brings in unchecked packages |
| A database setting on a private connection was called a certain fault, though it only leaks when requests share a connection | It is a lead, and a fault only where the project shows a pool or a pooler |
| One fetch was reported twice, and a page's own fetch was reported as a server's | Reported once, where the address is built, and not at all for a page |

## Automated checks

| Check | Result for 2.0 |
|---|---|
| Script tests (`python3 -m unittest discover -s tests`) | PASS: 150 tests on Linux (Python 3.11 and 3.13), 106 of them for the audit scripts. CI runs them on Windows and Ubuntu for each pull request |
| Do the tests catch broken code? | PASS: 80 rules were removed from the audit scripts one at a time in a scratch copy, and a test failed each time. The packaging scripts had the same trial in 1.4, with 16 rules, not repeated since |
| Validator | PASS: 264 test IDs including all 74 original tests, sign-off checklist in sync, links, headings, counts, and source register |
| ZIP | PASS: 52 files under one `uecs/` folder |
| Source links | 116 links opened on 2026-12-22: none dead. The ISO/IEC 25010 page refuses scripts and was not re-read. The links added in 1.5 and 1.6 were read on 2026-12-24, some from copies saved up to eight weeks earlier. The links added in 2.0 were read on 2026-12-28 |
| Database steps | The customer separation steps for DATA-18 were run on a throwaway PostgreSQL 16 database and did what the text says. The steps for other databases and hosted services were not run |

These checks prove the package is consistent. They do not prove how a model behaves with it, and they are not an independent review or a certification.

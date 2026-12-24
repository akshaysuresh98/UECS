# Evaluation and validation results

- Revision: UECS 1.6
- Date: 2026-12-24
- Behavior cases: 34 (30 from version 1.5, plus 4 added in 1.6)

## Behavior cases

**None of these cases has been run in a real agent yet.** The PASS marks below come from an author-led tabletop walkthrough of an earlier version: a person compared the text with the expected answers. Versions 1.4 to 1.6 changed the description, the routing table, or the test catalogue, so run all 34 cases before relying on automatic skill selection or on how an agent behaves with this skill.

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

Version 1.6 answers the last row with a method for reading code (SEC-42), learned from four public audit skills. **That method has not been tried on a real project yet.** To find out whether it helps, audit one codebase with version 1.5 and again with 1.6, in separate sessions, and compare the confirmed findings and false alarms.

## Automated checks

| Check | Result for 1.6 |
|---|---|
| Script tests (`python3 -m unittest discover -s tests`) | PASS: 44 tests on Linux (Python 3.13). CI runs them on Windows and Ubuntu for each pull request |
| Do the tests catch broken code? | PASS for 1.4: 16 rules were removed from the scripts one at a time in a scratch copy, and a test failed each time. Not repeated for 1.5 or 1.6 |
| Validator | PASS: 245 test IDs including all 74 original tests, sign-off checklist in sync, links, headings, counts, and source register |
| ZIP | PASS: 39 files under one `uecs/` folder |
| Source links | 116 links opened on 2026-12-22: none dead. The ISO/IEC 25010 page refuses scripts and was not re-read. The links added in 1.5 and 1.6 were read on 2026-12-24, some from copies saved up to eight weeks earlier |

These checks prove the package is consistent. They do not prove how a model behaves with it, and they are not an independent review or a certification.

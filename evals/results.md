# Evaluation and validation results

- Revision: UECS 1.4
- Date: 2026-12-23
- Behavior cases: 29 (24 from version 1.3, plus 5 added in 1.4)

## Behavior cases

**No case has been run in a real agent yet.** The PASS marks below come from an author-led tabletop walkthrough of an earlier version: a person compared the text with the expected answers. Version 1.4 changed the description, the routing table, and the test catalogue, so run all 29 cases before relying on automatic skill selection or on how an agent behaves with this skill.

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

## Automated checks

| Check | Result for 1.4 |
|---|---|
| Script tests (`python3 -m unittest discover -s tests`) | PASS: 41 tests on Windows 11 (Python 3.14 and 3.15) and Ubuntu (Python 3.14). One symbolic-link test is skipped on Windows accounts that may not create links; it ran and passed on Ubuntu |
| Do the tests catch broken code? | PASS: 16 rules were removed from the scripts one at a time in a scratch copy, and a test failed each time |
| Validator | PASS: 240 test IDs including all 74 original tests, sign-off checklist in sync, links, headings, counts, and source register |
| ZIP | PASS: 37 files under one `uecs/` folder; Windows and Ubuntu builds are byte-for-byte the same |
| Source links | 116 links opened on 2026-12-22: none dead. The ISO/IEC 25010 page refuses scripts and was not re-read |

These checks prove the package is consistent. They do not prove how a model behaves with it, and they are not an independent review or a certification.

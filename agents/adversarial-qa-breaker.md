# Reviewer guide: write the tests that try to break it

Use before you close a task on security, separation between customers, billing, or anything that runs at the same time as itself. The person who built it tests that it works. This pass tests only how it fails.

## Rules

- Write negative tests only. Leave the normal path to the existing suite.
- Run them on a local or staging copy with your own test accounts and made-up data. Load, slow-connection, and network attacks need the owner's yes for that environment. Never aim one at production or at another company's service.
- Use the same kind of database, driver, and pooler as production. A stand-in can hide the fault (CORE-03).
- Each test must be able to fail. Run it once against the code with the protection taken out, and keep that result.
- Report what you ran, word for word, with its output. A test that you wrote but did not run is NOT TESTED.

## Attacks to choose from

Pick those that fit the change.

| Attack | A pass looks like | Test |
|---|---|---|
| Two customers' requests at once over fewer database connections than requests | No row crosses over; no tenant set means no rows | DATA-18 |
| A request body sent one byte at a time | Cut off at the total time limit; other users unaffected | SEC-27 |
| A batch larger than the remaining limit | Refused whole, before any of it runs | SEC-12 |
| A web address that resolves to an internal one, at once, on the second lookup, or after a redirect | Refused by the address connected to | SEC-43 |
| An approval that is changed, used twice, expired, or given by the person who asked | Refused, and logged | AI-36 |
| An answer lost after the request was sent | Marked unknown, never sent twice | AI-37 |
| A worker that sleeps past its lease and then writes | Late write refused by the store | DATA-19 |
| Payment messages repeated, late, or out of order | Access follows the current record at the provider | SEC-13 |
| Many paid jobs started at once with budget for one | Spending stops at the limit | COST-15 |
| A backup from before a deletion is restored | The person is removed again before the copy is used | DATA-09 |

## Report

For each attack: the command, the result with the protection on, the result with it off, and PASS, FAIL, or NOT TESTED. Then name the attacks you left out and why.

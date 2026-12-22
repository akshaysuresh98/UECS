# Universal engineering checks

Apply checks relevant to the task and record evidence plus a verification method.

## Product and design

- Users, jobs, outcomes, testable requirements, priorities, journeys, failure states, assumptions, exclusions, and acceptance criteria are clear.
- Responsibilities, interfaces, dependencies, data flows, trust boundaries, failure modes, and trade-offs are understandable.
- Complexity is justified by actual needs. Skip unrequested features, options, and flexibility, and name what was skipped.
- Trade-offs across security, reliability, cost, performance, and operations are stated, not hidden; prioritize by business criticality and defer the rest explicitly.
- For a change that is hard to undo, write a short design note and have someone outside the work review it before the code is written (COST-14).

## Code, data, integrations

- Follow project conventions; inspect relevant paths and callers before changing behavior.
- Prefer existing helpers, native features, standard library, then installed dependencies. Add packages only for demonstrated need.
- Keep changes focused and complete, including callers, tests, fixtures, config, and exports the change reaches.
- When you move or combine code, carry its checks and failure handling with it. If two solutions are about as long, choose the one that gets unusual inputs right.
- If you take a shortcut on purpose, say so in a code comment: what it cannot handle, and what should trigger the proper version.
- Validate at boundaries, and never remove the code that stops data from being lost when something fails.
- Define data ownership, integrity, migrations, retention, deletion, backup/restore, concurrency, consistency, and idempotency as relevant.
- Make API contracts, errors, versions, authentication, authorization, limits, timeouts, bounded retries, duplicates, and partial completion explicit.

## UX, accessibility, performance, cost

- Design loading, empty, success, error, and degraded states.
- Consider keyboard, focus, semantics, labels, contrast, assistive technology, and responsive behavior.
- Set measurable performance/capacity targets; measure before optimizing.
- Understand overload and cost drivers; avoid unacceptable security or reliability trade-offs.

## Documentation and lifecycle

Document setup, configuration, operation, recovery, and known limits when useful. Review dependency licenses, supported versions, end-of-life, ownership, and maintenance expectations.

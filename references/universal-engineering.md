# Universal engineering checks

Apply checks relevant to the task and record evidence plus a verification method.

## Product and design

- Users, jobs, outcomes, testable requirements, priorities, journeys, failure states, assumptions, exclusions, and acceptance criteria are clear.
- Responsibilities, interfaces, dependencies, data flows, trust boundaries, failure modes, and trade-offs are understandable.
- Complexity is justified by actual needs.

## Code, data, integrations

- Follow project conventions; inspect relevant paths and callers before changing behavior.
- Prefer existing helpers, native features, standard library, then installed dependencies. Add packages only for demonstrated need.
- Keep changes focused and complete, including callers and regression coverage.
- Validate at boundaries; preserve error handling that prevents data loss.
- Define data ownership, integrity, migrations, retention, deletion, backup/restore, concurrency, consistency, and idempotency as relevant.
- Make API contracts, errors, versions, authentication, authorization, limits, timeouts, bounded retries, duplicates, and partial completion explicit.

## UX, accessibility, performance, cost

- Design loading, empty, success, error, and degraded states.
- Consider keyboard, focus, semantics, labels, contrast, assistive technology, and responsive behavior.
- Set measurable performance/capacity targets; measure before optimizing.
- Understand overload and cost drivers; avoid unacceptable security or reliability trade-offs.

## Documentation and lifecycle

Document setup, configuration, operation, recovery, and known limits when useful. Review dependency licenses, supported versions, end-of-life, ownership, and maintenance expectations.

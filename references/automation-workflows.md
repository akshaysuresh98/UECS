# Automation and workflow checks

For workflow engines, scheduled jobs, integrations, event handlers, RPA, and business process automation:

- State trigger, outcome, owner, inputs/outputs, data classes, and completion expectations.
- Map steps, state transitions, systems, credentials, side effects, retries, and failure branches.
- Define behavior for missing, stale, duplicate, or contradictory input.
- Authenticate triggers; validate signatures, timestamps, tenant, and allowed event type as relevant.
- Give connectors and identities minimum permissions. Bound runtime, payload, fan-out, calls, concurrency, and cost.
- Make repeatable steps idempotent. Retry transient failures only with bounded backoff; distinguish permanent errors.
- Record state/correlation IDs. Define compensation for partial completion; compensation may not undo external effects.
- Protect secrets. Require explicit approval before write or high-impact steps (payments, external messages, deletes) and provide safe pause, disable, or rollback.
- Test replay, duplicate events, timeout, quota, provider outage, malformed input, permission denial, and cancellation.
- Keep sanitized success/failure traces. Report untested steps and unauthorized external effects.

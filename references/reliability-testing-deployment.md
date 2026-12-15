# Reliability, testing, and deployment

## Testing

Select focused unit, integration, contract, end-to-end, security, performance, adversarial, and resilience checks proportional to risk. Test typical, boundary, invalid, duplicate, concurrent, timeout, and failure inputs where outcomes can change. Keep tests safe/reproducible; protect test data; investigate flakes; do not remove checks merely to pass a build.

A non-trivial logic change should leave a focused test or executable self-check. Verify changed behavior and failure modes, not only happy paths.

## Reliability and operations

Set timeouts, limits, backpressure, and bounded retries. Prevent retry storms/cascading failure; define graceful degradation. Make background work safely repeatable. Identify single points of failure and provider/database/region/credential outage responses. Define recovery objectives and verify backup restore when impact warrants it.

Use logs, metrics, traces, health checks, and audit records that help diagnosis without secrets or unnecessary personal data. Tie alerts to symptoms, owners, runbooks, and escalation. Record release version/config/correlation data.

## Deployment readiness

Use repeatable builds, separate environments/credentials, and verify dependencies/artifact provenance proportional to risk. Sequence schema and code for compatibility. Stage risky changes. Define and test rollback/forward-fix criteria. To undo commits already shared, use `git revert` (a new commit) rather than `git reset`, which rewrites history and can discard work. Obtain required release authority before production changes. Verify post-release health and user outcomes; never claim deployment success without evidence.

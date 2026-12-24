# Security and privacy checks

Threat model proportional to exposure, sensitivity, and impact. Translate applicable guidance into verifiable requirements rather than copying a full checklist.

Identify assets, actors, entry points, trust boundaries, sensitive data, privileges, dependencies, attacker capability, impacts, likelihood, controls, and evidence.

- Enforce authentication and authorization separately at relevant function/object boundaries; prevent privilege escalation and tenant crossover.
- Review injection, request forgery, path traversal, unsafe upload/deserialization, sessions, resource exhaustion, and unsafe output handling where relevant.
- Validate and encode for exact use; parameterize database queries; bound request size, time, concurrency, memory, and cost.
- Protect secrets with managed storage, scoped credentials, rotation, redaction, and access audit.
- Use maintained crypto libraries with explicit key lifecycle. Minimize personal data and define retention/deletion.
- Inventory dependencies and provenance; maintain lockfiles; review origin/license; remove unused packages.
- Review build scripts, plugins, actions, registries, artifacts, credentials, CI permissions, runner isolation, and logs.
- Pin/lock CI inputs, separate build/deploy authority, and verify provenance proportional to risk.
- GitHub Actions: default `GITHUB_TOKEN` to read-only and grant more per job; pin actions to a full commit SHA from the action's own repo; pass untrusted context (PR titles, branch names) through an environment variable, never inline in `run`; avoid `pull_request_target`/`workflow_run` unless privileged context is needed, and never check out untrusted PR code there; prefer OIDC over long-lived cloud secrets; put `.github/workflows` under CODEOWNERS; avoid self-hosted runners on public repos. Dependabot does not alert on SHA-pinned actions, so review those separately.
- Containers: control of the Docker daemon is host root, so limit who can reach the socket/API (TLS or SSH); set cgroup resource limits; keep the default capability set or drop all and add back only what is needed; consider rootless mode or user-namespace remapping; use signed images where trust matters.
- APIs: check object-level, property-level, and function-level authorization separately, plus resource consumption, sensitive business flows, SSRF, inventory of exposed versions, and unsafe consumption of third-party APIs (OWASP API Top 10, 2023).
- Treat third-party skills, plugins, and MCP servers like installed software: review instructions, scripts, and network calls before use.
- For AI, treat prompts/retrieval/tools/output/skills as untrusted; enforce permissions outside prompts and test prompt injection, exfiltration, excessive agency, memory, and inter-agent trust.
- Plan for misuse as well as intrusion: for each feature, ask how someone could use it as designed to spam, scrape, defraud, or harm a person, then pick from the [abuse tests](tests-abuse-safety.md).
- Limit what your own staff, support tools, and developer machines can reach; a phished employee or a persuaded support agent is a common way in (SEC-35, SEC-39).
- Publish packages and releases through trusted publishing (short-lived OIDC credentials) rather than long-lived registry tokens (SEC-31).
- Define vulnerability intake (a policy and `security.txt`), containment, communication, repair, verification, and recurrence prevention. After fixing a security bug, search for the same pattern elsewhere and add a guard (SEC-38). Record gaps and accountable exceptions.
- Know your legal reporting deadlines before an incident (GOV-10). Since 2026-09-11, makers of products with digital elements sold in the EU must report exploited vulnerabilities and severe incidents, starting with a warning within 24 hours.
- When you have the source, read it as well as testing it: map the ways in, follow the risky paths, and try to prove each finding wrong before you report it. The same page says what scanners can and cannot find ([reading the code](code-reading.md)).
- An AI agent in a GitHub workflow reads text that strangers write. Limit who can start it, what it can read, and what its token can do (AI-35).
- To check coverage against a named list (OWASP, CISA, Microsoft SDL), use the [coverage map](coverage-map.md).

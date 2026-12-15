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
- For AI, treat prompts/retrieval/tools/output/skills as untrusted; enforce permissions outside prompts and test prompt injection, exfiltration, excessive agency, memory, and inter-agent trust.
- Define vulnerability intake, containment, communication, repair, verification, and recurrence prevention. Record gaps and accountable exceptions.

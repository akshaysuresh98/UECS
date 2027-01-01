# UECS 2.0 — 460-concept crosswalk (Part 1: concepts 1–111)

**Status:** Working crosswalk; mappings are candidate coverage, not a claim that a test has passed or that every subtopic is fully covered.  
**Source:** User-supplied 460-concept catalogue, original numbering preserved.  
**UECS baseline:** 264 named tests on `uecs-2.0-architecture`.  
**Repository safety:** This file is created only on `uecs-2.0-architecture`; `main` is not targeted.

## Classification

- **Mapped** — one or more existing UECS tests plausibly verify the concept.
- **Partial** — an existing test is relevant but does not, by its title alone, establish complete coverage.
- **Concept** — engineering knowledge/architecture subject; no distinct test is implied by the concept name.
- **Gap candidate** — likely requires a more explicit acceptance criterion or dedicated test; not yet approved as a new test.

A mapping is deliberately conservative. Test names are evidence of intended scope, not proof of implementation or execution. Detailed test specifications must be inspected before final coverage is declared.

## Crosswalk

| # | Original concept | Classification | Candidate UECS test mapping / rationale |
|---:|---|---|---|
| 1 | Rate Limiting | Mapped | SEC-12; PERF-18; ABUSE-07 |
| 2 | Caching | Mapped | PERF-20; SEC-25 |
| 3 | Load Balancing | Partial | PERF-05; PERF-07; PERF-15; OPS-03 |
| 4 | Reverse Proxies | Partial | SEC-25; SEC-17; OPS-03 |
| 5 | API Gateways | Partial | SEC-05; SEC-12; SEC-28; OPS-03 |
| 6 | CI/CD | Mapped | SEC-19; SEC-31; OPS-01; OPS-11 |
| 7 | Docker | Mapped | SEC-32; OPS-03 |
| 8 | Kubernetes | Mapped | SEC-32; OPS-03; OPS-12 |
| 9 | Service Discovery | Partial | OPS-03; PERF-14 |
| 10 | Circuit Breakers | Partial | PERF-07; PERF-09; PERF-14 |
| 11 | Timeouts | Mapped | PERF-14; AI-18 |
| 12 | Retries | Mapped | PERF-14; PERF-19 |
| 13 | Exponential Backoff | Partial | PERF-19; detailed retry policy needs explicit criteria |
| 14 | Idempotency | Mapped | CORE-13; SEC-18 |
| 15 | Message Queues | Mapped | PERF-21; OPS-03 |
| 16 | Pub/Sub | Partial | PERF-21; DATA-11 |
| 17 | Event-Driven Architecture | Partial | DATA-11; DATA-12; OPS-03 |
| 18 | Distributed Transactions | Partial | DATA-10; CORE-12 |
| 19 | Saga Pattern | Partial | DATA-10; CORE-11 |
| 20 | Dead Letter Queues | Mapped | PERF-21 |
| 21 | Cron Jobs | Partial | OPS-03; CORE-11 |
| 22 | WebSockets | Mapped | SEC-37; RE-05 |
| 23 | Long Polling | Partial | SEC-37; PERF-17 |
| 24 | Server-Sent Events | Partial | SEC-37; PERF-17 |
| 25 | Database Indexing | Partial | DATA-04; PERF-13 |
| 26 | Query Optimization | Mapped | DATA-04; COST-03 |
| 27 | N+1 Queries | Partial | DATA-04; PERF-13 |
| 28 | Connection Pooling | Mapped | DATA-17; DATA-18 |
| 29 | Read Replicas | Partial | DATA-10; PERF-05; PERF-15 |
| 30 | Sharding | Partial | DATA-04; DATA-10; PERF-05 |
| 31 | Partitioning | Partial | DATA-04; DATA-10; PERF-13 |
| 32 | Replication | Partial | DATA-10; PERF-15; OPS-05 |
| 33 | Leader Election | Partial | DATA-19; PERF-07 |
| 34 | CAP Theorem | Concept | Architectural principle; assess implications through ARCH-01; COST-14; DATA-10 |
| 35 | Eventual Consistency | Mapped | DATA-10; DATA-20 |
| 36 | Optimistic Locking | Partial | DATA-10; CORE-12 |
| 37 | Pessimistic Locking | Partial | DATA-10; CORE-12 |
| 38 | Distributed Locks | Partial | DATA-19; CORE-12 |
| 39 | Race Conditions | Mapped | CORE-12 |
| 40 | Deadlocks | Partial | CORE-12; DATA-10 |
| 41 | Memory Leaks | Partial | PERF-06; PERF-04; CORE-25 |
| 42 | Garbage Collection | Concept | Runtime characteristic; evaluate through PERF-04; PERF-06; PERF-22 |
| 43 | Thread Safety | Partial | CORE-12; CORE-25 |
| 44 | Backpressure | Partial | PERF-18; PERF-21; PERF-09 |
| 45 | Autoscaling | Mapped | PERF-05; PERF-11; OPS-03 |
| 46 | Horizontal Scaling | Mapped | PERF-05; PERF-11 |
| 47 | Vertical Scaling | Mapped | PERF-05; PERF-11 |
| 48 | CDN | Partial | PERF-12; PERF-23; SEC-25 |
| 49 | Edge Caching | Partial | PERF-20; SEC-25 |
| 50 | Cache Invalidation | Partial | PERF-20; DATA-01 |
| 51 | Feature Flags | Mapped | CORE-19; OPS-02 |
| 52 | Blue-Green Deployment | Mapped | OPS-11; OPS-10 |
| 53 | Canary Releases | Mapped | OPS-11; OPS-06 |
| 54 | Rolling Deployments | Mapped | OPS-11; OPS-10 |
| 55 | Rollbacks | Mapped | OPS-10; LAUNCH-05 |
| 56 | Health Checks | Mapped | OPS-06; OPS-20 |
| 57 | Liveness & Readiness Probes | Partial | OPS-06; OPS-03 |
| 58 | Monitoring | Mapped | OPS-06 |
| 59 | Logging | Mapped | OPS-18; SEC-20 |
| 60 | Distributed Tracing | Partial | OPS-18; OPS-06; AI-09 |
| 61 | Metrics | Mapped | OPS-06; OPS-19; DATA-12 |
| 62 | Alerts | Mapped | OPS-07; COST-09 |
| 63 | SLOs | Mapped | OPS-09 |
| 64 | SLTs | Partial | OPS-09; metric/target definition needs explicit criteria |
| 65 | Error Budgets | Mapped | OPS-09 |
| 66 | Observability | Partial | OPS-06; OPS-07; OPS-18; OPS-20 |
| 67 | Secrets Management | Mapped | SEC-08; OPS-13 |
| 68 | IAM | Mapped | OPS-14; SEC-03; SEC-04 |
| 69 | OAuth | Mapped | SEC-28; SEC-03 |
| 70 | JWT Rotation | Partial | SEC-14; SEC-28; OPS-13 |
| 71 | TLS | Mapped | SEC-07; SEC-17; OPS-13 |
| 72 | Encryption at Rest | Mapped | SEC-07 |
| 73 | Encryption in Transit | Mapped | SEC-07; SEC-17 |
| 74 | WAF | Partial | SEC-17; SEC-27; SEC-33 |
| 75 | DDoS Protection | Mapped | SEC-27; SEC-12; PERF-18 |
| 76 | CORS | Mapped | SEC-17 |
| 77 | CSRF | Mapped | SEC-24 |
| 78 | SQL Injection | Mapped | SEC-15 |
| 79 | XSS | Mapped | SEC-15; SEC-17 |
| 80 | SSRF | Mapped | SEC-24; SEC-43 |
| 81 | Database Migrations | Mapped | DATA-05; CORE-18 |
| 82 | Schema Versioning | Mapped | DATA-07; DATA-05 |
| 83 | Disaster Recovery | Mapped | OPS-05; OPS-04 |
| 84 | Backups | Mapped | OPS-04; OPS-24 |
| 85 | Failover | Mapped | PERF-15; OPS-05 |
| 86 | Multi-Region Deployment | Partial | PERF-15; OPS-03; DATA-13 |
| 87 | Chaos Engineering | Mapped | PERF-10 |
| 88 | Cost Optimization | Mapped | COST-01; COST-03; COST-07 |
| 89 | Cold Starts | Mapped | PERF-16 |
| 90 | Serverless Limits | Partial | PERF-11; PERF-16; COST-03 |
| 91 | Latency | Mapped | PERF-06; PERF-12; PERF-16 |
| 92 | Throughput | Mapped | PERF-01; PERF-05 |
| 93 | p99 Latency | Partial | PERF-01; PERF-12; percentile acceptance criteria must be specified |
| 94 | Tail Latency | Partial | PERF-01; PERF-14; percentile and workload criteria must be specified |
| 95 | Network Partitions | Partial | PERF-09; PERF-10; PERF-17 |
| 96 | Clock Skew | Partial | DATA-20; CORE-17 |
| 97 | DNS | Partial | OPS-13; SEC-26; OPS-20 |
| 98 | TCP vs UDP | Concept | Protocol choice; assess fit through ARCH-01; PERF-17; RE-05 |
| 99 | HTTP/2 & HTTP/3 | Partial | SEC-25; SEC-37; PERF-17 |
| 100 | gRPC | Partial | SEC-37; SEC-05; RE-05 |
| 101 | Webhooks | Mapped | SEC-18; CORE-21; CORE-13 |
| 102 | API Versioning | Mapped | CORE-24; SEC-05 |
| 103 | Semantic Versioning | Partial | CORE-24; RE-10 |
| 104 | Infrastructure as Code | Mapped | OPS-12; SEC-19 |
| 105 | Terraform | Partial | OPS-12; tool-specific implementation is not implied |
| 106 | Helm Charts | Partial | OPS-12; SEC-32 |
| 107 | Build Caching | Partial | PERF-20; SEC-31; build-cache integrity needs explicit criteria |
| 108 | Dependency Hell | Partial | COST-06; SEC-09; OPS-17 |
| 109 | Production Incidents | Mapped | OPS-08; OPS-16; GOV-10 |
| 110 | On-Call | Mapped | OPS-16; OPS-08 |
| 111 | Postmortems | Partial | OPS-08; GOV-06; blameless learning and action follow-through need explicit criteria |

## Initial observations

1. The baseline already contains broad tests for common operational and security topics, but a broad test title does not guarantee that all named subtopics have explicit procedures or pass criteria.
2. Concepts such as CAP theorem, TCP/UDP selection, and garbage collection are knowledge or design subjects; they should not automatically become standalone tests.
3. Some areas deserve deeper specification review before deciding whether they are gaps: service discovery, circuit breakers, distributed transactions, cache invalidation, clock skew, multi-region behaviour, and percentile latency.
4. This part does not add new UECS test IDs. Any additions must be justified after reviewing detailed test specifications and checking overlap across all 264 tests.

## Next parts

- Part 2: concepts 112–218 (API, architecture, database, distributed systems, security, operations, AI foundations).
- Part 3: concepts 219–326 (agent runtime, context, memory, tools, protocols, orchestration, durable execution).
- Part 4: concepts 327–460 (evaluation, observability, agent security, model infrastructure, economics, knowledge, coding agents, adaptation, multimodal).
- Final synthesis: deduplicated concept register, crosswalk, uncovered verification objectives, proposed tests, and count reconciliation.

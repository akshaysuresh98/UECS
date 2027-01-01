# UECS 2.0 — Test inventory and concept deduplication baseline

## Scope and provenance

Extracted from all 13 detailed test-category files on branch `uecs-2.0-architecture` (based on `claude/uecs-v2`).

- UECS test rows extracted: **269**.
- Unique test IDs: **269**.
- Duplicate test IDs found: **0**.
- This file lists named UECS tests only. It does not pretend that the separate 460-concept catalogue has been merged or deduplicated.

## Complete UECS test inventory

### abuse-safety (15)

- **ABUSE-01** — Fake account and bulk sign-up testing
- **ABUSE-02** — Account takeover resistance
- **ABUSE-03** — Message and verification abuse testing
- **ABUSE-04** — Scraping and bulk harvesting testing
- **ABUSE-05** — Card testing and payment fraud testing
- **ABUSE-06** — Promotion, referral, trial, and credit abuse testing
- **ABUSE-07** — Free-tier and compute abuse testing
- **ABUSE-08** — Spam, phishing, and malware hosting testing
- **ABUSE-09** — Content moderation and reporting testing
- **ABUSE-10** — Harassment and personal safety testing
- **ABUSE-11** — Child safety and age check testing
- **ABUSE-12** — Impersonation and brand abuse testing
- **ABUSE-13** — Enforcement and appeal tooling testing
- **ABUSE-14** — Abuse monitoring and loss limits
- **ABUSE-15** — Scalping, inventory, and vote manipulation testing

### ai-agents (43)

- **AI-01** — AI model evaluation
- **AI-02** — Hallucination testing
- **AI-03** — Prompt injection testing
- **AI-04** — RAG retrieval evaluation
- **AI-05** — Context retention testing
- **AI-06** — Output consistency testing
- **AI-07** — Model drift testing
- **AI-08** — Tool-use accuracy testing
- **AI-09** — Agent behaviour testing
- **AI-10** — Agent permission and action governance
- **AI-11** — Human-in-the-loop validation
- **AI-12** — Cost and token efficiency testing
- **AI-13** — Safety and jailbreak red teaming
- **AI-14** — Bias and fairness testing
- **AI-15** — Sensitive data leakage via AI
- **AI-16** — Structured output and schema validity
- **AI-17** — Refusal and over-refusal calibration
- **AI-18** — AI latency and timeout testing
- **AI-19** — Model and prompt change regression and fallback
- **AI-20** — Data and memory poisoning testing
- **AI-21** — Runaway loop and resource limit testing
- **AI-22** — Multi-agent handoff testing
- **AI-23** — Grader and LLM-judge validation
- **AI-24** — Sycophancy and honesty testing
- **AI-25** — AI transparency and disclosure check
- **AI-26** — AI supply chain check
- **AI-27** — Agent identity and delegated access testing
- **AI-28** — Code execution and sandbox escape testing
- **AI-29** — MCP server and connector security testing
- **AI-30** — Agent stop, undo, and containment testing
- **AI-31** — Shadow mode and staged autonomy
- **AI-32** — AI misuse monitoring and enforcement
- **AI-33** — Voice, image, and video AI testing
- **AI-34** — Trained-model readiness testing
- **AI-35** — AI agents in the build pipeline
- **AI-36** — Approval binding and approval screen testing
- **AI-37** — Outside change with an unknown result
- **AI-38** — Scoring and missing-data testing
- **AI-39** — Durable agent execution and checkpoint recovery
- **AI-40** — Context provenance, freshness and invalidation
- **AI-41** — Knowledge graph integrity and entity resolution
- **AI-42** — Coding-agent workspace and change isolation
- **AI-43** — Multimodal alignment and cross-modal retrieval

### spec-and-docs (4)

- **ARCH-01** — Stack and constraint compatibility check
- **ARCH-02** — Preserve before replace
- **ARCH-03** — Specification integrity check
- **ARCH-04** — Execution boundary check

### core (27)

- **CORE-01** — Functional testing
- **CORE-02** — Unit testing
- **CORE-03** — Integration testing
- **CORE-04** — End-to-end testing
- **CORE-05** — Regression testing
- **CORE-06** — Compatibility testing
- **CORE-07** — Acceptance testing
- **CORE-08** — Smoke testing
- **CORE-09** — Static analysis, linting, and type checking
- **CORE-10** — Contract testing
- **CORE-11** — Boundary, negative, and error-path testing
- **CORE-12** — Concurrency and race-condition testing
- **CORE-13** — Idempotency and duplicate-request testing
- **CORE-14** — Property-based and fuzz testing
- **CORE-15** — Mutation testing
- **CORE-16** — Visual regression testing
- **CORE-17** — Localization, time zone, currency, and date testing
- **CORE-18** — Installation, upgrade, and uninstall testing
- **CORE-19** — Feature flag and configuration combination testing
- **CORE-20** — Code review
- **CORE-21** — Notification and email testing
- **CORE-22** — Exploratory testing and bug bash
- **CORE-23** — Dogfood and beta testing
- **CORE-24** — Backward compatibility and deprecation testing
- **CORE-25** — Memory safety and sanitizer testing
- **CORE-26** — Test suite health check
- **CORE-27** — Formal specification or model checking

### cost-architecture (15)

- **COST-01** — Infrastructure cost testing
- **COST-02** — API cost testing
- **COST-03** — Resource utilisation testing
- **COST-04** — Architecture fitness testing
- **COST-05** — Technical debt assessment
- **COST-06** — Dependency risk assessment
- **COST-07** — Capacity planning
- **COST-08** — Unit economics check
- **COST-09** — Budget, quota, and cost anomaly alerts
- **COST-10** — Vendor lock-in and exit plan
- **COST-11** — Maintainability and code quality metrics
- **COST-12** — Single point of failure and bus factor review
- **COST-13** — Billing, metering, and tax accuracy testing
- **COST-14** — Architecture and design review
- **COST-15** — Spend reservation and separate ledgers

### data (20)

- **DATA-01** — Data integrity testing
- **DATA-02** — Data quality testing
- **DATA-03** — Data validation testing
- **DATA-04** — Database performance testing
- **DATA-05** — Data migration testing
- **DATA-06** — Privacy and data governance testing
- **DATA-07** — Schema and data contract testing
- **DATA-08** — Reconciliation testing
- **DATA-09** — Retention and deletion verification
- **DATA-10** — Transaction and consistency testing
- **DATA-11** — Pipeline and ETL testing
- **DATA-12** — Analytics and event tracking validation
- **DATA-13** — Data residency and cross-border transfer check
- **DATA-14** — Privacy impact and privacy threat review
- **DATA-15** — De-identification and non-production data check
- **DATA-16** — Experiment and metric validity testing
- **DATA-17** — Database connection verification
- **DATA-18** — Tenant isolation under connection pooling
- **DATA-19** — Worker lease and overwrite testing
- **DATA-20** — Dated and derived data testing

### governance-release (16)

- **GOV-01** — Requirements traceability
- **GOV-02** — Regulatory and legal compliance check
- **GOV-03** — Open-source licence compliance
- **GOV-04** — Policy and documentation accuracy
- **GOV-05** — Third-party and vendor risk review
- **GOV-06** — Audit trail and accountability check
- **GOV-07** — Safety and hazard analysis
- **GOV-08** — Support and handover readiness
- **GOV-09** — Release sign-off gate
- **GOV-10** — Breach and incident notification readiness
- **GOV-11** — AI system inventory and risk classification
- **GOV-12** — Sanctions, export, and financial-crime check
- **GOV-13** — Intellectual property and brand clearance
- **GOV-14** — Security and privacy training check
- **GOV-15** — README and clean setup check
- **GOV-16** — Contact rules by country

### launch (9)

- **LAUNCH-01** — Launch plan and go/no-go rule
- **LAUNCH-02** — Launch rehearsal
- **LAUNCH-03** — Live configuration check
- **LAUNCH-04** — Launch traffic and quota readiness
- **LAUNCH-05** — Off-switch drill
- **LAUNCH-06** — Launch staffing and communication readiness
- **LAUNCH-07** — App store and marketplace review readiness
- **LAUNCH-08** — Data and service cutover testing
- **LAUNCH-09** — Post-launch watch and review

### infrastructure-operations (27)

- **OPS-01** — Deployment testing
- **OPS-02** — Configuration testing
- **OPS-03** — Infrastructure testing
- **OPS-04** — Backup and restore testing
- **OPS-05** — Disaster recovery testing
- **OPS-06** — Monitoring validation
- **OPS-07** — Alert validation
- **OPS-08** — Incident response testing
- **OPS-09** — SLO and error budget validation
- **OPS-10** — Rollback testing
- **OPS-11** — Progressive delivery testing
- **OPS-12** — Infrastructure as code and policy testing
- **OPS-13** — Certificate, domain, and secret rotation and expiry drill
- **OPS-14** — Access and IAM review
- **OPS-15** — Environment parity testing
- **OPS-16** — Runbook and on-call readiness
- **OPS-17** — Runtime and dependency end-of-life check
- **OPS-18** — Log and audit trail validation
- **OPS-19** — Delivery metrics review
- **OPS-20** — External uptime and synthetic checks
- **OPS-21** — Configuration and data-file push safety
- **OPS-22** — Client-side error and crash reporting
- **OPS-23** — Emergency access and lockout drill
- **OPS-24** — Mass deletion and ransomware recovery drill
- **OPS-25** — Repository structure and history check
- **OPS-26** — Data files in the repository
- **OPS-27** — Graceful shutdown testing

### performance-reliability (23)

- **PERF-01** — Load testing
- **PERF-02** — Stress testing
- **PERF-03** — Spike testing
- **PERF-04** — Endurance (soak) testing
- **PERF-05** — Scalability testing
- **PERF-06** — Reliability testing
- **PERF-07** — Fault tolerance testing
- **PERF-08** — Recovery testing
- **PERF-09** — Resilience testing
- **PERF-10** — Chaos testing
- **PERF-11** — Breakpoint and capacity limit testing
- **PERF-12** — Front-end performance and Core Web Vitals
- **PERF-13** — Volume and large-data testing
- **PERF-14** — Dependency failure and timeout testing
- **PERF-15** — Failover testing
- **PERF-16** — Cold start and startup time testing
- **PERF-17** — Network condition testing
- **PERF-18** — Overload and load shedding testing
- **PERF-19** — Retry, sync, and thundering-herd testing
- **PERF-20** — Cache correctness and cold-cache testing
- **PERF-21** — Queue backlog and poison-message testing
- **PERF-22** — Mobile and client resource testing
- **PERF-23** — Image and media optimisation

### reverse-engineering (12)

- **RE-01** — Binary analysis
- **RE-02** — Network traffic analysis
- **RE-03** — API behaviour analysis
- **RE-04** — Application behaviour analysis
- **RE-05** — Protocol analysis
- **RE-06** — Runtime instrumentation
- **RE-07** — Reverse-engineering validation
- **RE-08** — Software bill of materials check
- **RE-09** — Release artifact integrity check
- **RE-10** — Patch and version diffing
- **RE-11** — Forensic readiness check
- **RE-12** — Mobile package analysis

### security (45)

- **SEC-01** — Vulnerability assessment
- **SEC-02** — Penetration testing
- **SEC-03** — Authentication testing
- **SEC-04** — Authorisation testing
- **SEC-05** — API security testing
- **SEC-06** — Data leakage testing
- **SEC-07** — Encryption testing
- **SEC-08** — Secrets management testing
- **SEC-09** — Supply chain security testing
- **SEC-10** — Adversarial and abuse testing
- **SEC-11** — Threat modelling
- **SEC-12** — Rate limiting and anti-automation
- **SEC-13** — Payment and money-flow integrity
- **SEC-14** — Session management testing
- **SEC-15** — Injection and input handling testing
- **SEC-16** — Business logic testing
- **SEC-17** — Security configuration, headers, and CORS
- **SEC-18** — Webhook and integration security
- **SEC-19** — Automated security scanning in CI
- **SEC-20** — Security logging and alerting
- **SEC-21** — Exceptional-condition handling
- **SEC-22** — Mobile app security testing
- **SEC-23** — Multi-tenant isolation testing
- **SEC-24** — Browser-side and request forgery testing
- **SEC-25** — HTTP, cache, and proxy attack testing
- **SEC-26** — Domain, DNS, and email spoofing check
- **SEC-27** — Denial-of-service resilience testing
- **SEC-28** — OAuth, SSO, and federation testing
- **SEC-29** — File upload and document processing testing
- **SEC-30** — Third-party script and tag testing
- **SEC-31** — Build pipeline and release path attack testing
- **SEC-32** — Container, Kubernetes, and cloud workload testing
- **SEC-33** — External attack surface discovery
- **SEC-34** — Vulnerability disclosure and patch response drill
- **SEC-35** — Admin tool, support, and insider misuse testing
- **SEC-36** — Desktop, extension, and CLI client security testing
- **SEC-37** — GraphQL, WebSocket, WebRTC, and streaming API testing
- **SEC-38** — Vulnerability class and variant check
- **SEC-39** — Developer workstation and account security check
- **SEC-40** — Red team and detection validation
- **SEC-41** — Cryptography inventory and post-quantum plan
- **SEC-42** — Source code reading
- **SEC-43** — Server-side fetch protection at connection time
- **SEC-44** — Outbound traffic and reputation check
- **SEC-45** — Text normalisation and look-alike testing

### ux-accessibility (13)

- **UX-01** — Usability testing
- **UX-02** — Accessibility testing (WCAG)
- **UX-03** — Cross-device and cross-browser testing
- **UX-04** — Navigation testing
- **UX-05** — Human error testing
- **UX-06** — User journey validation
- **UX-07** — UI state testing
- **UX-08** — Content and error message review
- **UX-09** — Form and input usability
- **UX-10** — Onboarding and first-run testing
- **UX-11** — Consent, cookies, and dark-pattern review
- **UX-12** — Public site launch check
- **UX-13** — Structured data and AI search check

## Deduplication rule for the 460-concept catalogue

The 460 numbered entries are engineering concepts, while UECS test IDs describe verification activities. The merge must therefore classify each concept as one of:

1. **Exact duplicate test** — same verification objective and materially equivalent procedure; merge into the existing UECS test and preserve the concept's source reference.
2. **Covered concept, not a test** — already addressed by one or more UECS tests; retain as a concept-to-test mapping, not as another test.
3. **Distinct test gap** — introduces a materially different verification objective, acceptance criterion, or failure mode; propose a new test only after review.
4. **Concept only** — useful knowledge or architecture topic with no direct test implied; retain in the concept catalogue.
5. **Synonym / overlap** — merge labels and aliases under a canonical concept ID while preserving original numbering as legacy aliases.

Do not delete a concept merely because a similarly named test exists. A test can cover only part of a concept.

## Required source to finish the merge

The exact original 460-item numbered list must be supplied or made available as a file before a defensible item-by-item deduplication can be completed. It was not present in the accessible UECS repository files inspected for this inventory. Do not reconstruct or invent its entries from section headings or memory summaries.

## Category counts

| Category | Tests |
|---|---:|
| abuse-safety | 15 |
| ai-agents | 43 |
| spec-and-docs | 4 |
| core | 27 |
| cost-architecture | 15 |
| data | 20 |
| governance-release | 16 |
| launch | 9 |
| infrastructure-operations | 27 |
| performance-reliability | 23 |
| reverse-engineering | 12 |
| security | 45 |
| ux-accessibility | 13 |
| **Total** | **269** |

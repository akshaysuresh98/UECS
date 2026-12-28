# Coverage map

Use this to answer "does UECS cover X?" or to find the tests behind a well-known list. It maps each item to the UECS tests that address it. A mapping means that the tests look at that risk. It is not a claim of compliance with the list, which has its own detailed requirements. Versions and links are in the [source register](source-register.md).

## Contents

- Application security: OWASP Top 10, API Top 10, ASVS, Web Security Testing Guide
- AI security: OWASP LLM, Agentic, and MCP Top 10s, AISVS
- Abuse: OWASP Automated Threats
- Pipeline and programme: OWASP CI/CD Top 10, Microsoft SDL, CISA Secure by Design pledge
- Open-source audit skills: vibe-security, slopsec, vibe-check, Trail of Bits
- Launch, operations, and quality: Google launch checklist, AWS Well-Architected, ISO/IEC 25010
- What UECS does not cover

## Application security

### OWASP Top 10 (2025)

| Item | Tests |
|---|---|
| A01 Broken Access Control | SEC-04, SEC-15, SEC-23, SEC-24, SEC-43, DATA-18 |
| A02 Security Misconfiguration | SEC-17, SEC-32, OPS-02, OPS-03 |
| A03 Software Supply Chain Failures | SEC-09, SEC-31, COST-06, RE-08 |
| A04 Cryptographic Failures | SEC-07, SEC-41 |
| A05 Injection | SEC-15, SEC-24 |
| A06 Insecure Design | SEC-11, SEC-16, COST-14 |
| A07 Authentication Failures | SEC-03, SEC-14, SEC-28, ABUSE-02 |
| A08 Software or Data Integrity Failures | SEC-18, SEC-31, RE-09 |
| A09 Security Logging and Alerting Failures | SEC-20, SEC-40, OPS-18 |
| A10 Mishandling of Exceptional Conditions | SEC-21, CORE-11 |

### OWASP API Security Top 10 (2023)

| Item | Tests |
|---|---|
| API1 Broken Object Level Authorization | SEC-04, SEC-23 |
| API2 Broken Authentication | SEC-03, SEC-14, SEC-28 |
| API3 Broken Object Property Level Authorization | SEC-05, SEC-06 |
| API4 Unrestricted Resource Consumption | SEC-12, SEC-27, COST-02 |
| API5 Broken Function Level Authorization | SEC-04, SEC-05 |
| API6 Unrestricted Access to Sensitive Business Flows | SEC-16, ABUSE-05, ABUSE-06, ABUSE-15 |
| API7 Server Side Request Forgery | SEC-15, SEC-18, SEC-43 |
| API8 Security Misconfiguration | SEC-17, SEC-25 |
| API9 Improper Inventory Management | SEC-05, SEC-33, RE-03 |
| API10 Unsafe Consumption of APIs | SEC-18, CORE-10, PERF-14 |

### OWASP ASVS (5.0.0) chapters

| Item | Tests |
|---|---|
| V1 Encoding and Sanitization | SEC-15, SEC-45 |
| V2 Validation and Business Logic | DATA-03, SEC-16 |
| V3 Web Frontend Security | SEC-24, SEC-30 |
| V4 API and Web Service | SEC-05, SEC-25, SEC-37 |
| V5 File Handling | SEC-29 |
| V6 Authentication | SEC-03 |
| V7 Session Management | SEC-14 |
| V8 Authorization | SEC-04, SEC-23, DATA-18 |
| V9 Self-contained Tokens | SEC-14 |
| V10 OAuth and OIDC | SEC-28 |
| V11 Cryptography | SEC-07, SEC-41 |
| V12 Secure Communication | SEC-07, DATA-17 |
| V13 Configuration | SEC-08, SEC-17 |
| V14 Data Protection | SEC-06, DATA-06 |
| V15 Secure Coding and Architecture | CORE-09, CORE-12, SEC-09, COST-14 |
| V16 Security Logging and Error Handling | SEC-20, SEC-21 |
| V17 WebRTC | SEC-37 |

### OWASP Web Security Testing Guide (v4.2) areas

| Item | Tests |
|---|---|
| Information gathering | SEC-33 |
| Configuration and deployment management | SEC-17, SEC-26, OPS-02 |
| Identity management | SEC-03, ABUSE-01 |
| Authentication | SEC-03, ABUSE-02 |
| Authorization | SEC-04 |
| Session management | SEC-14, SEC-24 |
| Input validation | SEC-15, SEC-25 |
| Error handling | SEC-21 |
| Weak cryptography | SEC-07 |
| Business logic | SEC-13, SEC-16, SEC-29 |
| Client-side | SEC-24, SEC-37 |
| API testing | SEC-05, SEC-37 |

## AI security

### OWASP Top 10 for LLM applications (2026)

| Item | Tests |
|---|---|
| LLM01 Prompt Injection | AI-03, AI-35 |
| LLM02 Sensitive Information Disclosure | AI-15 |
| LLM03 Excessive Agency | AI-10, AI-27, AI-30, AI-36 |
| LLM04 Supply Chain | AI-26 |
| LLM05 Data and Model Poisoning | AI-20, AI-26 |
| LLM06 Unbounded Consumption | AI-12, AI-21, SEC-12, ABUSE-07 |
| LLM07 Misinformation | AI-02, AI-24 |
| LLM08 Hidden Context Exposure | AI-15 |
| LLM09 Vector and Embedding Weaknesses | AI-04, AI-20 |
| LLM10 Improper Output Handling | AI-16 |

### OWASP Top 10 for Agentic Applications (2026)

| Item | Tests |
|---|---|
| ASI01 Agent Goal Hijack | AI-03, AI-09 |
| ASI02 Tool Misuse and Exploitation | AI-08, AI-10, AI-36, AI-37 |
| ASI03 Identity and Privilege Abuse | AI-27 |
| ASI04 Agentic Supply Chain Vulnerabilities | AI-26, AI-29, AI-35 |
| ASI05 Unexpected Code Execution | AI-28 |
| ASI06 Memory and Context Poisoning | AI-20 |
| ASI07 Insecure Inter-Agent Communication | AI-22 |
| ASI08 Cascading Failures | AI-21, AI-22, PERF-09 |
| ASI09 Human-Agent Trust Exploitation | AI-11, AI-24, AI-25, AI-36 |
| ASI10 Rogue Agents | AI-10, AI-30, AI-31 |

### OWASP MCP Top 10 (2025, beta)

The step numbers are in the [AI-29 procedure](tests-ai-agents.md#ai-29-mcp-servers-and-connectors).

| Item | Tests |
|---|---|
| MCP01 Token Mismanagement and Secret Exposure | AI-29 steps 1, 2, and 8; SEC-08 |
| MCP02 Privilege Escalation via Scope Creep | AI-29 steps 3 and 4; AI-27 |
| MCP03 Tool Poisoning | AI-29 step 10 |
| MCP04 Supply Chain Attacks and Dependency Tampering | AI-26; AI-29 step 9 |
| MCP05 Command Injection and Execution | AI-28; AI-29 step 5 |
| MCP06 Prompt Injection via Contextual Payloads | AI-03; AI-29 step 11 |
| MCP07 Insufficient Authentication and Authorization | AI-29 steps 1, 3, and 7 |
| MCP08 Lack of Audit and Telemetry | AI-29 step 8; SEC-20 |
| MCP09 Shadow MCP Servers | AI-29 step 9 |
| MCP10 Context Injection and Over-Sharing | AI-15; AI-29 steps 8 and 12 |

### OWASP AISVS (1.01) chapters

| Item | Tests |
|---|---|
| C01 Training Data | AI-20, AI-34 |
| C02 Input Validation | AI-03, AI-33 |
| C03 Model Lifecycle | AI-19, AI-34 |
| C04 Infrastructure | AI-28, SEC-32 |
| C05 Access Control and Identity | AI-04, AI-27 |
| C06 Supply Chain | AI-26 |
| C07 Model Behavior | AI-02, AI-13, AI-16, AI-17 |
| C08 Memory, Embeddings, and Vector Database | AI-04, AI-05, AI-20 |
| C09 Orchestration and Agentic Action | AI-10, AI-21, AI-22, AI-30 |
| C10 MCP Security | AI-29 |
| C11 Adversarial Robustness | AI-13, AI-33 |
| C12 Monitoring and Logging | AI-07, AI-32, SEC-20 |

## Abuse

### OWASP Automated Threats to Web Applications

| Item | Tests |
|---|---|
| OAT-001 Carding, OAT-010 Card Cracking, OAT-012 Cashing Out | ABUSE-05 |
| OAT-002 Token Cracking | ABUSE-06, SEC-12 |
| OAT-003 Cost-Inflation Fraud | ABUSE-03, ABUSE-07, DATA-12 |
| OAT-004 Fingerprinting, OAT-018 Footprinting | SEC-17, SEC-33 |
| OAT-005 Scalping, OAT-013 Sniping, OAT-021 Denial of Inventory | ABUSE-15 |
| OAT-006 Expediting | SEC-16 |
| OAT-007 Credential Cracking, OAT-008 Credential Stuffing | ABUSE-02, SEC-03, SEC-12 |
| OAT-009 CAPTCHA Defeat | ABUSE-01, SEC-12 |
| OAT-011 Scraping | ABUSE-04 |
| OAT-014 Vulnerability Scanning | SEC-01, SEC-20 |
| OAT-015 Denial of Service | SEC-27 |
| OAT-016 Skewing | ABUSE-15, DATA-16 |
| OAT-017 Spamming | ABUSE-03, ABUSE-08 |
| OAT-019 Account Creation | ABUSE-01 |
| OAT-020 Account Aggregation | ABUSE-04, SEC-28 |

## Pipeline and programme

### OWASP Top 10 CI/CD Security Risks

| Item | Tests |
|---|---|
| 1 Insufficient Flow Control Mechanisms | SEC-31, CORE-20 |
| 2 Inadequate Identity and Access Management | OPS-14, SEC-39 |
| 3 Dependency Chain Abuse | SEC-09, COST-06 |
| 4 Poisoned Pipeline Execution | SEC-31, AI-35 |
| 5 Insufficient Pipeline-Based Access Controls | SEC-31, OPS-14 |
| 6 Insufficient Credential Hygiene | SEC-08, OPS-13 |
| 7 Insecure System Configuration | SEC-17, OPS-03 |
| 8 Ungoverned Usage of Third-Party Services | GOV-05, OPS-14 |
| 9 Improper Artifact Integrity Validation | SEC-09, RE-09 |
| 10 Insufficient Logging and Visibility | SEC-20, OPS-18 |

### Microsoft Security Development Lifecycle practices

| Item | Tests |
|---|---|
| Security standards, metrics, and governance | GOV-01, GOV-02, GOV-09 |
| Proven security features, languages, and frameworks | COST-06, COST-14 |
| Security design review and threat modelling | SEC-11, COST-14, ARCH-01 to ARCH-04 |
| Cryptography standards | SEC-07, SEC-41 |
| Software supply chain | SEC-09, RE-08, AI-26 |
| Engineering environment | SEC-31, SEC-39 |
| Security testing | SEC-01, SEC-02, SEC-19, SEC-42, CORE-14 |
| Operational platform security | SEC-32, OPS-03 |
| Security monitoring and response | SEC-20, SEC-34, OPS-08 |
| Security training | GOV-14 |

### CISA Secure by Design pledge goals

| Item | Tests |
|---|---|
| Multi-factor authentication | SEC-03, SEC-39 |
| Default passwords | SEC-17 |
| Reducing whole classes of vulnerability | SEC-38 |
| Security patches | SEC-34, OPS-17 |
| Vulnerability disclosure policy | SEC-34 |
| CVEs | SEC-34 |
| Evidence of intrusions | SEC-20, RE-11 |

## Open-source audit skills

UECS was compared with four public audit skills on 2026-12-24. UECS uses its own words and copies none of their text or code. Links and licences are in the [source register](source-register.md).

### vibe-security areas

| Item | Tests |
|---|---|
| Secrets and environment variables | SEC-08, OPS-13 |
| Database access control | SEC-04, SEC-23; row A2 of [AI-built apps](ai-built-apps.md) |
| Authentication and authorization | SEC-03, SEC-04, SEC-14 |
| Rate limiting and abuse prevention | SEC-12, COST-09, ABUSE-07 |
| Payment security | SEC-13 |
| Mobile security | SEC-22 |
| AI and LLM integration | AI-03, AI-10, AI-12, AI-16 |
| Deployment configuration | SEC-17, SEC-33, OPS-02 |
| Data access and input validation | SEC-15, DATA-03 |

slopsec (50 checks) and vibe-check (17 categories) cover the same ground, and their checks map to the tests above plus SEC-07, SEC-09, SEC-20, SEC-21, SEC-24, SEC-29, and OPS-04.

### Trail of Bits skills that apply to web, SaaS, and AI apps

| Item | Tests |
|---|---|
| audit-context-building | SEC-42 steps 1 and 2 |
| spec-to-code-compliance | SEC-42 step 4; CORE-07 |
| static-analysis | SEC-42 step 5; SEC-19 |
| fp-check | SEC-42 step 6 |
| variant-analysis | SEC-42 step 7; SEC-38 |
| differential-review | [Reading a change](code-reading.md#reading-a-change-instead-of-a-whole-app); CORE-20 |
| insecure-defaults, sharp-edges | OPS-02, SEC-21; SEC-42 step 3 |
| agentic-actions-auditor | AI-35 |
| supply-chain-risk-auditor | SEC-09, COST-06 |
| mutation-testing, property-based-testing | CORE-14, CORE-15 |

Use the originals for work UECS does not go into: C, C++, and Rust review, fuzzing setup, cryptographic timing, and smart contracts.

## Launch, operations, and quality

### Google SRE launch coordination checklist

| Item | Tests |
|---|---|
| Architecture | COST-04, COST-14 |
| Machines and datacentres | OPS-03, COST-07 |
| Volume estimates, capacity, and performance | LAUNCH-04, PERF-01, PERF-11 |
| System reliability and failover | PERF-07, PERF-15, PERF-18, OPS-05 |
| Monitoring and server management | OPS-06, OPS-07, OPS-20 |
| Security | SEC-02, SEC-11 |
| Automation and manual tasks | OPS-01, OPS-16 |
| Growth issues | COST-07, PERF-05 |
| External dependencies | PERF-14, GOV-05, LAUNCH-04 |
| Schedule and rollout planning | LAUNCH-01, LAUNCH-05, OPS-11 |

### AWS Well-Architected pillars

| Item | Tests |
|---|---|
| Operational excellence | OPS-01, OPS-08, OPS-16, OPS-19 |
| Security | SEC-01 to SEC-45 as they apply |
| Reliability | PERF-06 to PERF-10, PERF-15, OPS-04, OPS-05, OPS-27 |
| Performance efficiency | PERF-01 to PERF-05, COST-03 |
| Cost optimization | COST-01, COST-02, COST-08, COST-09 |
| Sustainability | Not covered; see below |

### ISO/IEC 25010:2023 quality characteristics

| Item | Tests |
|---|---|
| Functional suitability | CORE-01, CORE-07 |
| Performance efficiency | PERF-01, PERF-13, PERF-23, COST-03 |
| Compatibility | CORE-06, CORE-10, CORE-24 |
| Interaction capability | UX-01, UX-02, UX-05 |
| Reliability | PERF-06, PERF-07, PERF-08 |
| Security | SEC-01 to SEC-45 as they apply |
| Maintainability | COST-05, COST-11, CORE-26, GOV-15 |
| Flexibility | CORE-18, PERF-05, COST-10 |
| Safety | GOV-07, LAUNCH-05, AI-30 |

## What UECS does not cover

UECS is for software, SaaS, AI systems, and automations. These areas have their own standards, and UECS does not replace them. If one applies, say so in the report, name the standard, and bring in someone qualified.

| Area | Where to look |
|---|---|
| Consumer connected devices and firmware | ETSI EN 303 645 |
| Medical device software | IEC 62304 |
| Road vehicles | ISO 26262 (safety), ISO/SAE 21434 (security) |
| Aircraft software | DO-178C |
| Industrial control systems | IEC 62443 |
| Smart contracts and blockchains | OWASP Smart Contract Security Verification Standard |
| Environmental impact of running software | AWS sustainability pillar, Green Software Foundation |
| Frontier AI model safety (weapons, cyber, loss of control) | The model developer's own safety framework |

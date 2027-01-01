# UECS 2.0 — 460-concept crosswalk (Part 2: concepts 112–218)

**Status:** Working crosswalk; mappings are candidate coverage, not proof of complete verification.  
**Source:** User-supplied numbered catalogue. Original numbering and labels are preserved.  
**Baseline:** 264 UECS 2.0 tests on `uecs-2.0-architecture`.

## Crosswalk

| # | Original concept | Classification | Candidate UECS test mapping / rationale |
|---:|---|---|---|
| 112 | REST API Design Principles | Partial | SEC-05; CORE-10; ARCH-03 |
| 113 | API Pagination (Cursor & Offset) | Partial | SEC-05; CORE-11; PERF-13 |
| 114 | API Filtering, Sorting & Search | Partial | SEC-05; CORE-11; DATA-03 |
| 115 | Request Validation & Sanitization | Mapped | SEC-15; DATA-03; CORE-11 |
| 116 | API Contracts & Contract Testing | Mapped | CORE-10; DATA-07 |
| 117 | OpenAPI / Swagger | Partial | CORE-10; GOV-04; documentation validity needs explicit criteria |
| 118 | API Composition | Partial | SEC-05; PERF-14; ARCH-04 |
| 119 | Backend for Frontend (BFF) | Concept | Architecture pattern; review via ARCH-01; ARCH-04; SEC-05 |
| 120 | GraphQL | Mapped | SEC-37; SEC-05 |
| 121 | API Key Management | Mapped | SEC-08; SEC-03; OPS-13 |
| 122 | Webhook Signature Verification | Mapped | SEC-18 |
| 123 | API Deprecation Strategies | Mapped | CORE-24; GOV-04 |
| 124 | Request/Response Serialization | Partial | CORE-10; CORE-11; DATA-07 |
| 125 | Monolithic Architecture | Concept | Architecture pattern; ARCH-01; COST-14 |
| 126 | Modular Monolith | Concept | Architecture pattern; ARCH-01; COST-14 |
| 127 | Microservices Architecture | Concept | Architecture pattern; ARCH-01; COST-14; PERF-05 |
| 128 | Service-Oriented Architecture (SOA) | Concept | Architecture pattern; ARCH-01; COST-14 |
| 129 | Domain-Driven Design (DDD) | Concept | Design approach; ARCH-03; COST-14 |
| 130 | CQRS (Command Query Responsibility Segregation) | Partial | DATA-10; DATA-07; ARCH-01 |
| 131 | Event Sourcing | Partial | DATA-01; DATA-10; DATA-08 |
| 132 | Transactional Outbox Pattern | Partial | DATA-10; DATA-11; CORE-13 |
| 133 | Change Data Capture (CDC) | Partial | DATA-11; DATA-12; DATA-01 |
| 134 | Strangler Fig Pattern | Concept | Migration strategy; DATA-05; CORE-24; ARCH-01 |
| 135 | Sidecar Pattern | Concept | Architecture pattern; SEC-32; OPS-03 |
| 136 | Service Mesh | Partial | SEC-32; SEC-17; PERF-14; OPS-03 |
| 137 | Workflow Orchestration | Partial | DATA-11; OPS-03; AI-09 |
| 138 | ACID Properties | Mapped | DATA-10; DATA-01 |
| 139 | BASE Properties | Concept | Consistency model; DATA-10; DATA-20 |
| 140 | Database Normalization | Partial | DATA-01; DATA-02; COST-14 |
| 141 | Denormalization | Partial | DATA-01; DATA-04; PERF-13 |
| 142 | Database Isolation Levels | Partial | DATA-10; CORE-12 |
| 143 | MVCC (Multi-Version Concurrency Control) | Partial | DATA-10; DATA-20 |
| 144 | Write-Ahead Logging (WAL) | Partial | DATA-01; OPS-04; OPS-05 |
| 145 | B-Tree & LSM-Tree | Concept | Storage/index structures; DATA-04; PERF-13 |
| 146 | Query Execution Plans | Partial | DATA-04; COST-03 |
| 147 | Materialized Views | Partial | DATA-04; DATA-10; DATA-12 |
| 148 | Database Connection Management | Mapped | DATA-17; DATA-18 |
| 149 | Data Warehousing | Partial | DATA-11; DATA-12; DATA-02 |
| 150 | ETL & ELT Pipelines | Mapped | DATA-11; DATA-02; DATA-03 |
| 151 | Data Lineage | Mapped | DATA-06; DATA-14; GOV-06 |
| 152 | Distributed Consensus (Raft & Paxos) | Concept | Distributed coordination; DATA-19; PERF-07; COST-14 |
| 153 | Quorum Reads & Writes | Partial | DATA-10; PERF-15 |
| 154 | Consistent Hashing | Concept | Distribution strategy; PERF-05; DATA-10 |
| 155 | Vector Clocks | Concept | Ordering/conflict model; DATA-20; DATA-10 |
| 156 | Logical Clocks (Lamport Clocks) | Concept | Ordering model; DATA-20; CORE-17 |
| 157 | Split-Brain Prevention | Partial | PERF-07; PERF-15; DATA-19 |
| 158 | Fencing Tokens | Partial | DATA-19; CORE-12 |
| 159 | Leases & Distributed Coordination | Partial | DATA-19; CORE-12 |
| 160 | Gossip Protocol | Concept | Distributed membership/propagation; PERF-09; PERF-10 |
| 161 | Merkle Trees | Concept | Integrity/reconciliation technique; DATA-01; DATA-08 |
| 162 | Bloom Filters | Concept | Probabilistic data structure; DATA-04; PERF-13 |
| 163 | Exactly-Once Processing Semantics | Partial | DATA-10; CORE-13; PERF-21 |
| 164 | At-Least-Once & At-Most-Once Delivery | Partial | DATA-10; CORE-13; PERF-21 |
| 165 | Cascading Failures | Mapped | PERF-07; PERF-09; PERF-10; PERF-14 |
| 166 | RBAC (Role-Based Access Control) | Mapped | SEC-04; SEC-23; OPS-14 |
| 167 | ABAC (Attribute-Based Access Control) | Partial | SEC-04; SEC-23 |
| 168 | Multi-Tenant Isolation | Mapped | SEC-23; DATA-18 |
| 169 | Row-Level Security | Partial | SEC-23; DATA-18; DATA-06 |
| 170 | Attribute-Level / Field-Level Authorization | Partial | SEC-04; SEC-23; SEC-06 |
| 171 | Audit Trails & Audit Logging | Mapped | GOV-06; OPS-18; SEC-20 |
| 172 | Data Encryption Key Management (KMS) | Partial | SEC-07; SEC-08; OPS-13 |
| 173 | Key Rotation | Mapped | OPS-13; SEC-08 |
| 174 | Mutual TLS (mTLS) | Partial | SEC-07; SEC-17; SEC-18 |
| 175 | HMAC & Digital Signatures | Partial | SEC-18; SEC-07; RE-09 |
| 176 | Content Security Policy (CSP) | Partial | SEC-17; SEC-30 |
| 177 | SSRF Prevention & Egress Controls | Mapped | SEC-43; SEC-44; SEC-24 |
| 178 | Data Residency & Data Retention Policies | Mapped | DATA-13; DATA-09; GOV-02 |
| 179 | Unit Testing | Mapped | CORE-02 |
| 180 | Integration Testing | Mapped | CORE-03 |
| 181 | End-to-End Testing | Mapped | CORE-04 |
| 182 | Contract Testing | Mapped | CORE-10 |
| 183 | Load Testing | Mapped | PERF-01 |
| 184 | Stress Testing | Mapped | PERF-02 |
| 185 | Spike Testing | Mapped | PERF-03 |
| 186 | Soak Testing | Mapped | PERF-04 |
| 187 | Benchmarking | Partial | PERF-01; PERF-06; explicit baseline and repeatability criteria needed |
| 188 | Performance Profiling | Partial | PERF-06; PERF-12; CORE-25 |
| 189 | Test-Driven Development (TDD) | Concept | Development practice; evidence can be inspected through CORE-02; CORE-26 |
| 190 | Dependency Management & Vulnerability Scanning | Mapped | SEC-09; SEC-19; COST-06 |
| 191 | Configuration Management | Mapped | OPS-02; OPS-12 |
| 192 | Infrastructure Drift Detection | Mapped | OPS-12; OPS-02 |
| 193 | VPC & Network Segmentation | Partial | SEC-32; SEC-17; OPS-03 |
| 194 | Subnets, Routing & NAT | Partial | SEC-32; SEC-17; OPS-03 |
| 195 | Ingress & Egress Control | Mapped | SEC-17; SEC-43; SEC-44 |
| 196 | Container Networking | Partial | SEC-32; OPS-03 |
| 197 | Container Security | Mapped | SEC-32; SEC-09 |
| 198 | Artifact Registries | Partial | SEC-09; SEC-31; RE-09 |
| 199 | GitOps | Partial | OPS-11; OPS-12; SEC-31 |
| 200 | Policy as Code | Mapped | OPS-12; SEC-19 |
| 201 | Disaster Recovery Testing | Mapped | OPS-05; OPS-04 |
| 202 | RTO (Recovery Time Objective) | Partial | OPS-05; PERF-08; target validation needs explicit thresholds |
| 203 | RPO (Recovery Point Objective) | Partial | OPS-05; OPS-04; target validation needs explicit thresholds |
| 204 | Graceful Degradation | Mapped | OPS-27; PERF-07; PERF-09; PERF-18 |
| 205 | LLM Inference Architecture | Partial | AI-01; AI-18; AI-26 |
| 206 | Model Routing & Fallback | Mapped | AI-19; AI-18; AI-12 |
| 207 | Token Budget Management | Mapped | AI-12; AI-21 |
| 208 | Semantic Caching | Partial | PERF-20; AI-04; AI-12 |
| 209 | Embedding Generation Pipelines | Partial | DATA-11; AI-04; AI-01 |
| 210 | Vector Databases & Vector Indexing | Partial | AI-04; DATA-04; DATA-01 |
| 211 | Retrieval-Augmented Generation (RAG) | Mapped | AI-04; AI-02; AI-15 |
| 212 | Hybrid Search & Reranking | Partial | AI-04; AI-01; AI-38 |
| 213 | Context Window Management | Partial | AI-05; AI-12; AI-18 |
| 214 | Prompt Injection Defence | Mapped | AI-03; AI-13; AI-29 |
| 215 | AI Agent Orchestration | Partial | AI-09; AI-22; AI-30 |
| 216 | Tool Calling & Function Execution | Mapped | AI-08; AI-10; AI-16 |
| 217 | Agent Sandboxing & Execution Isolation | Mapped | AI-28; AI-10; SEC-32 |
| 218 | LLM Evaluation & Observability | Mapped | AI-01; AI-23; AI-18; OPS-06 |

## Review notes and unresolved scope

- The mappings above identify candidate tests by their current UECS IDs. They do not establish that a test specification contains adequate cases, thresholds, evidence requirements, or platform-specific procedures.
- Concepts classified as **Concept** are not omissions by default. They may be design principles or implementation patterns best assessed as part of architecture review rather than as standalone tests.
- High-priority detailed-specification reviews include API pagination and authorization, database isolation and concurrency, distributed coordination, exactly-once claims, tenant row/field isolation, key management, RTO/RPO targets, semantic-cache isolation, vector retrieval quality, and agent orchestration boundaries.
- No new test IDs are proposed in this part.

## Next parts

- Part 3: concepts 219–326.
- Part 4: concepts 327–460.
- Final synthesis: deduplicated concept register, crosswalk, uncovered verification objectives, proposed tests, and count reconciliation.

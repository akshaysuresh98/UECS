# UECS 2.0 — 460-concept deduplication and coverage synthesis

**Status:** Initial synthesis of the four working crosswalk parts. This is not a final certification or a declaration that mapped tests are adequate.  
**Source concept catalogue:** User-supplied concepts numbered 1–460.  
**UECS baseline:** 264 named tests across 13 test-category files on `uecs-2.0-architecture`.  
**Branch safety:** This document is committed only to `uecs-2.0-architecture`. No changes are made to `main`.

## 1. Deliverables and coverage

| Artifact | Scope |
|---|---|
| `UECS-2.0-460-CONCEPT-CROSSWALK-PART-01.md` | Concepts 1–111 |
| `UECS-2.0-460-CONCEPT-CROSSWALK-PART-02.md` | Concepts 112–218 |
| `UECS-2.0-460-CONCEPT-CROSSWALK-PART-03.md` | Concepts 219–326 |
| `UECS-2.0-460-CONCEPT-CROSSWALK-PART-04.md` | Concepts 327–460 |
| `UECS-2.0-TEST-INVENTORY-AND-DEDUPLICATION.md` | Existing 264-test inventory |

The four crosswalk parts account for the full numbered range 1–460. Every concept retains its original number and wording. Each row has a candidate mapping to existing UECS tests or is classified as a design/knowledge concept.

## 2. Important interpretation

The 460 items are **engineering concepts**, not 460 proposed tests. UECS currently has **264 named tests** in the inspected baseline. The crosswalk therefore does not subtract a test from a concept count or treat a concept-to-test mapping as an exact duplicate.

Use these separate concepts:

- **Concept deduplication:** Remove repeated labels or consolidate synonyms while retaining original source numbers as aliases.
- **Test coverage mapping:** Link a concept to existing verification activities.
- **Test gap analysis:** Identify a missing verification objective, acceptance criterion, or failure mode after reviewing the detailed test specifications.
- **Test addition:** Create a new test only when the objective is distinct and not already covered.

A mapped concept is not automatically fully covered. The mapped test may need more explicit procedures, evidence, thresholds, or negative cases.

## 3. Clear duplicate and overlap candidates

### 3.1 Exact repeated concept label

| Canonical concept | Original references | Decision |
|---|---|---|
| Prompt Injection Defence | #214 and #358 | Treat as one canonical concept with both original references retained. Keep the separate context of its two sections in the cross-reference metadata. |

This is the only clear exact repeated label identified in the supplied numbered list during this initial pass. It should not be used to imply that there are no semantic overlaps.

### 3.2 Related concepts that must not be collapsed automatically

| References | Concepts | Why they remain distinct |
|---|---|---|
| #80 and #177 | SSRF; SSRF Prevention & Egress Controls | The latter adds prevention and outbound-control scope beyond the vulnerability class. |
| #67 and #172–173 | Secrets Management; KMS; Key Rotation | General secret lifecycle, cryptographic key management, and rotation have different scopes. |
| #14 and #163–164 | Idempotency; delivery semantics | Idempotency is not the same as exactly-once, at-least-once, or at-most-once delivery. |
| #15–20 and #132–133 | Queues/events; outbox; CDC | Related messaging and data propagation patterns, but distinct failure modes. |
| #51–55 and #199 | Feature flags/deployment strategies; GitOps | Release controls and Git-driven operational reconciliation are not synonyms. |
| #60 and #343–357 | Distributed tracing; agent observability concepts | Agent-specific trace dimensions extend beyond generic tracing. |
| #68–70 and #166–170 | IAM/OAuth/JWT; RBAC/ABAC/field authorization | Identity protocols and authorization models are related but not interchangeable. |
| #205–218 and #375–390 | Model infrastructure concepts | The later section expands routing and inference concerns; preserve distinct routing dimensions. |
| #225, #232, #267, #431, #445 | Runtime, tool, worktree, and skill isolation | Different isolation boundaries and threat models. |
| #233–248 and #404–418 | Context engineering and knowledge infrastructure | Context assembly and knowledge graph/data lifecycle overlap but are not identical. |
| #249–261 and #353–355, #367 | Memory and inspection/security | Memory lifecycle, observability, and isolation are distinct assurance concerns. |

## 4. Preliminary coverage observations

These are observations from concept titles and the 264-test inventory, not final adequacy findings.

### Areas with direct existing test mappings

- Common security controls: rate limiting, injection, SSRF, secrets, OAuth/federation, tenant isolation.
- Core software testing: unit, integration, end-to-end, contract, regression, fuzz and concurrency testing.
- Reliability and operations: load, stress, soak, chaos, failover, rollback, monitoring, alerts, backups and recovery.
- AI foundations: model evaluation, prompt injection, RAG retrieval, tool-use accuracy, agent permissions, agent stop/containment, model fallback, evaluation and multimodal AI.

### Areas with broad or partial mappings that require specification review

- Distributed coordination: consensus, quorum, fencing tokens, leases, split-brain prevention and clock models.
- Data correctness: transaction isolation, temporal consistency, CDC/outbox, lineage, entity resolution and graph synchronization.
- API platform quality: pagination, API composition, serialization, schema compatibility and detailed authorization.
- Agent runtime: durable execution, checkpoints, replay, compensation, scheduling and cancellation.
- Context and memory: provenance, freshness, conflict resolution, tenant isolation, deletion and poisoning.
- Interoperability: MCP/A2A capability discovery, transport, identity, protocol versioning and gateway translation.
- Agent observability and economics: trace completeness, task-level attribution, metering reconciliation and online evaluation.
- Coding-agent infrastructure: repository understanding, worktree isolation, terminal execution, multi-file change validation and autonomous SDLC.
- Multimodal systems: cross-modal retrieval, synchronization, spatial-temporal reasoning and multimodal memory.

## 5. Proposed detailed-specification review queue

The following are **review candidates**, not approved new test IDs.

| Review ID | Subject | Existing tests to inspect first | What must be demonstrated |
|---|---|---|---|
| GAP-R01 | Distributed coordination and fencing | DATA-19; DATA-10; CORE-12; PERF-07 | Stale-owner prevention, lease expiry, split-brain behaviour and safe recovery |
| GAP-R02 | Temporal and clock correctness | DATA-20; CORE-17; DATA-10 | Clock skew tolerance, ordering, conflict handling and reproducible time-based results |
| GAP-R03 | API authorization depth | SEC-04; SEC-05; SEC-23 | Object-, function-, row- and field-level authorization across tenant boundaries |
| GAP-R04 | Cache isolation and invalidation | PERF-20; SEC-25; SEC-23; DATA-01 | Stale data, tenant leakage, invalidation races and cache-key separation |
| GAP-R05 | Durable agent workflow recovery | AI-30; AI-09; DATA-10; OPS-05 | Crash recovery, checkpoint integrity, replay safety and side-effect compensation |
| GAP-R06 | Context provenance and freshness | AI-04; AI-05; DATA-06; DATA-20 | Source attribution, temporal validity, conflict resolution and deletion propagation |
| GAP-R07 | Memory lifecycle and isolation | AI-20; AI-05; DATA-09; SEC-23 | Poisoning, cross-session/tenant leakage, retention and deletion |
| GAP-R08 | Tool registry and supply-chain trust | AI-26; AI-29; AI-10; SEC-09 | Tool identity, schema integrity, version drift, poisoning and authorization |
| GAP-R09 | Agent identity and delegation | AI-27; AI-10; SEC-03; SEC-04 | Delegation scope, propagation, expiry, revocation and least privilege |
| GAP-R10 | Multi-agent consistency and failure | AI-22; AI-09; PERF-07; DATA-10 | Handoff integrity, shared-state conflicts, partial failure and recovery |
| GAP-R11 | Agent observability and trace safety | AI-09; AI-18; OPS-18; GOV-06 | Trace correlation, missing spans, redaction and evidence integrity |
| GAP-R12 | Agent economics and metering | AI-12; COST-02; COST-13; COST-09 | Per-task attribution, provider reconciliation, budget enforcement and quota races |
| GAP-R13 | Knowledge graph quality | DATA-01; DATA-02; DATA-07; AI-04 | Entity resolution ground truth, edge validity, provenance, temporal consistency and incremental updates |
| GAP-R14 | Coding-agent repository safety | AI-35; AI-28; SEC-36; OPS-25 | Worktree/branch boundaries, command permissions, destructive-action prevention and change validation |
| GAP-R15 | Multimodal quality and safety | AI-33; AI-01; AI-13; SEC-29 | Modality-specific quality, cross-modal grounding, synchronization and unsafe input handling |

## 6. Proposed test-addition policy

Do not assign new permanent test IDs until each review candidate has been compared against the full detailed specification of the mapped tests.

A new test is justified only if all of the following are true:

1. There is a distinct verification objective.
2. Existing tests do not already specify the relevant failure modes and acceptance criteria.
3. The test can be scoped independently or has a clear reason to be a separate test.
4. It has a reproducible procedure and required evidence.
5. It defines pass, fail, blocked and not-applicable outcomes.
6. It can be mapped to one or more assurance domains without duplicating another test.

If a concern is merely missing detail within an existing test, strengthen that test rather than adding a near-duplicate.

## 7. Count reconciliation

| Measure | Count | Meaning |
|---|---:|---|
| Original numbered concepts | 460 | User-supplied source catalogue |
| Clear exact duplicate labels identified | 1 repeated label pair | #214 and #358 |
| Canonical labels after this exact-label consolidation | 459 | Provisional; semantic overlap review remains |
| Existing UECS tests | 264 | Inventory baseline; 264 unique test IDs |
| Proposed new UECS test IDs | 0 | None approved in this initial pass |

The 459 figure is a **label-level provisional count**, not a claim that 459 distinct engineering ideas remain after all semantic deduplication. Further synonym and overlap decisions require a documented canonicalization review.

## 8. Next validation steps

1. Inspect all 264 detailed test specifications, not just their titles.
2. Validate each candidate mapping against the actual procedure, evidence and acceptance criteria.
3. Mark each mapping as full, partial, weak or not covered.
4. Review GAP-R01 through GAP-R15 and record evidence for each decision.
5. Amend existing tests where the objective already exists but specification detail is insufficient.
6. Propose new tests only for confirmed distinct gaps.
7. Update the machine-readable assurance model and crosswalk only after the decisions are reviewed.
8. Re-run ID uniqueness, reference integrity and schema validation.

## 9. Limitations

- This is a title-level candidate crosswalk. It is not yet a detailed test-specification audit.
- No repository implementation, runtime behaviour, security posture, or production readiness is certified by this document.
- No external standards mapping is asserted here.
- No claims are made that the mapped tests have been executed.
- The four parts preserve the source numbering and are the authoritative working mapping until detailed-specification review is complete.


## Test-specification adoption update

Following the detailed specification review, five new tests were adopted on branch `uecs-2.0-architecture`: AI-39 through AI-43. The test inventory therefore increases from 264 to 269 (AI/agentic category: 43). These additions are specification-level changes; no claim is made that the tests have been executed or that any product has passed them. See [the detailed adoption review](UECS-2.0-DETAILED-SPECIFICATION-GAP-REVIEW.md#10-adoption-update--ai-39-through-ai-43).

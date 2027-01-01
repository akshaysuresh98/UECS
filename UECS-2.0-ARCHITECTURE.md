# UECS 2.0 — Master Architecture and Specification

**Status:** Draft architecture proposal  
**Target standard version:** 2.0.0  
**Baseline:** UECS 1.6 on `main`, with the existing `claude/uecs-v2` development branch reviewed as a relevant predecessor  
**This document:** Architecture and migration specification only. It does not claim that the proposed mechanisms are implemented.

## 1. Purpose and design direction

UECS 2.0 is a universal, vendor-neutral engineering assurance standard for software systems and the organisations that design, build, secure, operate, and evolve them. It applies to conventional software, SaaS, APIs, infrastructure, developer platforms, AI-enabled systems, autonomous agents, and hybrid systems.

CLEAVE is a demanding reference application for validating the standard. It is not the definition, exclusive domain, or assumed architecture of UECS.

UECS is a decision and assurance method, not a mandate to adopt particular technologies, add unnecessary process, or execute every test on every project. The depth of assessment is proportional to exposure, sensitivity, autonomy, impact, scale, reversibility, and legal obligations.

### 1.1 Core principles

1. Evidence over assertion.
2. Risk-proportionate assurance.
3. Implementation is not verification; verification is not production proof.
4. Preserve existing working systems unless a replacement is justified.
5. Vendor and technology neutrality.
6. Explicit scope, authority, trust boundaries, and data handling.
7. Reproducibility and traceability.
8. Security, privacy, accessibility, reliability, and cost are design concerns.
9. Human accountability for consequential decisions.
10. No score may conceal a critical failure or missing mandatory evidence.

## 2. UECS 2.0 architecture

UECS 2.0 is organised into six cooperating layers.

### Layer 1 — Governance and assessment control

Defines scope, target, authority, risk profile, constraints, applicable obligations, exclusions, and decision ownership.

### Layer 2 — Engineering knowledge taxonomy

Organises engineering concepts, standards, practices, threat classes, architectural patterns, and domain-specific knowledge. The existing 460-concept catalogue is retained as a numbered reference baseline, not treated as exhaustive or as a list of mandatory technologies.

### Layer 3 — Requirements and control model

Translates applicable concepts and risks into testable requirements, control objectives, acceptance criteria, and applicability rules.

### Layer 4 — Test and evaluation catalogue

Contains reproducible tests, review procedures, static checks, runtime experiments, adversarial cases, human review tasks, and operational drills.

### Layer 5 — Evidence and assurance model

Records observations, artefacts, execution context, test results, provenance, confidence, residual risk, exceptions, and sign-off decisions.

### Layer 6 — Tooling and reporting

Provides validators, catalogue consistency checks, test selection, evidence manifests, sign-off generation, evaluation harnesses, and human-readable reports.

## 3. Universal engineering assurance domains

The following proposed taxonomy is a classification layer. It does not replace the existing test IDs or catalogue categories.

1. Product, requirements, and system boundaries.
2. Software architecture and design integrity.
3. Application and backend engineering.
4. API, protocol, and interface engineering.
5. Data architecture, databases, and governance.
6. Security architecture and threat management.
7. Privacy, legal, regulatory, and responsible use.
8. Identity, access control, and trust management.
9. Infrastructure, networking, and deployment.
10. Reliability, resilience, and business continuity.
11. Performance, capacity, and resource efficiency.
12. Testing, verification, and quality engineering.
13. Maintainability, developer experience, and lifecycle management.
14. Observability, operations, and incident response.
15. AI, models, and generative system assurance.
16. Agent runtime, autonomy, and execution governance.
17. Context, memory, retrieval, and knowledge infrastructure.
18. Tooling, integrations, and agent interoperability.
19. Intelligence, decision systems, and domain-specific analytics.
20. Economics, metering, billing, and commercial sustainability.
21. UX, accessibility, human factors, and product safety.
22. Supply chain, provenance, and software delivery integrity.
23. Abuse, fraud, misuse, and adversarial resilience.
24. Sustainability and environmental impact where material.

Projects select applicable domains based on scope and risk. A domain may be N/A only with a recorded rationale.

## 4. Concept-to-assurance traceability

UECS must connect knowledge to executable or reviewable assurance.

The canonical relationship is:

`Concept → Risk / Scenario → Requirement → Control Objective → Test → Evidence → Finding → Decision`

### 4.1 Concept

A stable reference to a technical concept, standard topic, threat, practice, or architectural concern. Preserve original concept numbering where an existing catalogue is incorporated.

### 4.2 Risk or scenario

A concrete way the system may fail, be misused, violate an obligation, or fail to meet a requirement.

### 4.3 Requirement

A testable statement of expected system behaviour or engineering property.

### 4.4 Control objective

A design or operational property that reduces the risk. Controls may be preventive, detective, corrective, or compensating.

### 4.5 Test

A reproducible procedure with preconditions, steps, expected results, evidence requirements, safety boundaries, and applicability.

### 4.6 Evidence

A traceable artefact or observation supporting a result. Evidence must be linked to the exact requirement and test execution.

Many-to-many mappings are permitted: one concept can lead to multiple requirements and tests; one test can provide evidence for multiple requirements. Mappings must explain coverage rather than imply that a broad concept is fully assured by a single test.

## 5. Master engineering knowledge catalogue

The existing 460 numbered concepts remain intact as a reference catalogue. Their numbering and labels must not be silently renumbered or rewritten during migration.

The 460 concepts cover:

- Backend fundamentals.
- Communication and databases.
- Scaling and deployment.
- Observability and security.
- Reliability and performance.
- Infrastructure and production engineering.
- API engineering.
- Software architecture.
- Database internals and data engineering.
- Distributed systems.
- Advanced security and governance.
- Testing and delivery.
- Advanced infrastructure.
- AI foundations.
- Agent runtime and execution.
- Context engineering.
- Agent memory.
- Tool execution.
- Agent interoperability.
- Multi-agent orchestration.
- Durable execution.
- Agent evaluation.
- Agent observability.
- Agent security.
- Model infrastructure.
- Agent economics.
- Agent knowledge infrastructure.
- Agentic software engineering.
- Agent learning and adaptation.
- Multimodal agent infrastructure.

### 5.1 Additional concept discovery

The catalogue is not exhaustive. UECS may add concepts when research and practical architecture analysis establish a material gap. New concepts require:

- Unique stable identifier.
- Definition and scope.
- Rationale for inclusion.
- Related domains and existing concepts.
- Applicable risks and requirements.
- Relevant primary sources.
- Whether it is a distinct concept or a synonym/overlap.
- Review and version history.

Do not add concepts merely because a technology is fashionable.

## 6. Test model

The existing named tests are retained as stable identifiers. UECS 2.0 may add tests, split a test, or retire a test only through a documented change process.

### 6.1 Canonical test record

Every test should define:

- Stable test ID.
- Title.
- Version.
- Assurance domain.
- Related concepts.
- Risk scenarios.
- Requirement IDs.
- Control objectives.
- What the test proves.
- Applicability conditions.
- Minimum risk profile.
- Preconditions and permissions.
- Environment and data requirements.
- Procedure.
- Expected result.
- Pass evidence.
- Failure conditions.
- Safety constraints.
- Automation level.
- Dependencies.
- Related tests.
- Known limitations.
- Source references.
- Owner / accountable role.
- Change history.

### 6.2 Test kinds

UECS distinguishes:

- Automated static checks.
- Unit and component tests.
- Integration and contract tests.
- End-to-end tests.
- Performance and resilience experiments.
- Security and adversarial tests.
- Data-quality and integrity tests.
- Model and agent evaluations.
- Manual architecture and code reviews.
- Operational drills.
- Compliance and governance evidence reviews.

A test written but not executed is not a passed test. An automated tool result proves only what the tool actually checked.

### 6.3 Test catalogue compatibility

The current repository has a 245-test, 12-category baseline on `main`. The existing `claude/uecs-v2` development branch contains a larger 264-test, 13-category catalogue and additional assurance scripts and reviewer guides. These are distinct repository states and must not be conflated.

Before adopting the larger catalogue into a release, reconcile all category files, test IDs, sign-off output, validators, tests, README, standard, skill metadata, and evaluation fixtures. Verify counts mechanically. Do not treat the 264 count as independently validated merely because it is documented.

Preserve stable IDs. Any new test must have a unique ID and a complete test record. Any split or retirement must retain a migration mapping from the prior ID.

## 7. Evidence model

### 7.1 Evidence classes

- Source evidence: code, configuration, schema, policy, dependency manifest.
- Test evidence: test output, reports, coverage, evaluation results.
- Runtime evidence: logs, traces, metrics, observed behaviour.
- Security evidence: scan output, threat model, penetration-test results, remediation verification.
- Operational evidence: runbooks, restore drills, incident records, SLO reports.
- Governance evidence: approvals, risk acceptance, privacy assessments, contracts, audit records.
- Independent evidence: reproducible third-party assessment or independent review.

Documentation may establish intent or a documented decision. It does not, by itself, prove that implementation or runtime behaviour works.

### 7.2 Evidence record

Every evidence item should include:

- Evidence ID.
- Related test and requirement IDs.
- Description.
- Evidence type.
- Source location or secure reference.
- Collection timestamp.
- System / environment identity.
- Relevant commit, build, release, or configuration identifier.
- Tool and version, where applicable.
- Operator or responsible role.
- Integrity hash where practical.
- Data classification and access restrictions.
- Limitations and confidence.
- Retention policy.

Do not place secrets, credentials, or unnecessary personal data in evidence bundles.

### 7.3 Evidence vocabulary

Keep the existing distinctions:

- Observed.
- Documented.
- Reproduced.
- Inferred.
- Unknown.
- Not tested.

A claim must not be promoted from inferred or documented to observed without supporting evidence.

## 8. Status and assurance maturity

### 8.1 Test execution status

Retain the existing execution statuses for compatibility:

- PASS.
- FAIL.
- BLOCKED.
- NOT TESTED.
- N/A, with reason.

### 8.2 Implementation maturity

Add a separate maturity dimension:

1. Not assessed.
2. Missing.
3. Partial.
4. Implemented.
5. Verified.
6. Production proven.

Maturity is not a test result. A control may be implemented but unverified; a test may pass in staging while production proof remains absent.

### 8.3 Assurance confidence

Confidence describes the strength and relevance of evidence:

- Low: indirect, incomplete, or weakly representative.
- Moderate: relevant evidence, but meaningful limitations remain.
- High: direct, reproducible, current evidence under representative conditions.
- Independent: high-confidence evidence additionally reviewed or reproduced by a suitably independent party.

Confidence must not replace a test status or erase a failure.

## 9. Risk and scoring

UECS 2.0 should use a transparent risk model rather than a single opaque quality score.

### 9.1 Risk assessment

Assess at minimum:

- Likelihood.
- Impact.
- Exposure.
- Data sensitivity.
- Autonomy and delegated authority.
- Scale and blast radius.
- Reversibility.
- Detectability.
- Legal / contractual consequence.
- Dependency concentration.

A simple likelihood × impact score may support prioritisation, but must be supplemented by context and criticality rules.

### 9.2 Severity

Retain a clear severity scale:

- Critical.
- High.
- Medium.
- Low.
- Informational.

Map existing P0–P3 priorities to the new severity vocabulary in the migration guide. Do not silently reinterpret historical findings.

### 9.3 Assurance reporting

Reports should present separate dimensions:

- Requirement coverage.
- Required-test completion.
- Verified-control proportion.
- Evidence confidence.
- Open findings by severity.
- Residual risk.
- Accepted exceptions.
- Production-proven controls.

Do not aggregate these into a single score unless the method, weights, limitations, and critical-failure override are disclosed.

### 9.4 Non-compensable failures

A high score in one area cannot compensate for a critical failure elsewhere. Examples include cross-tenant data exposure, exposed production secrets, unauthorised high-impact actions, unverified payment entitlements, and other applicable stop-ship conditions.

## 10. Risk profiles and test selection

Retain the existing risk profiles:

- Prototype.
- Internal / MVP.
- Production.
- High impact / autonomous.

Selection must consider actual system impact, not the label assigned by the project.

Test applicability is conditional. UECS must support:

- Required.
- Recommended.
- Optional.
- Not applicable with justification.
- Blocked by missing authority or prerequisites.

A full catalogue is a knowledge base, not a requirement to execute every test.

## 11. Agent-native assurance

Agentic systems require assurance beyond conventional API and model testing.

UECS 2.0 should explicitly assess:

1. Agent identity and workload identity.
2. Delegated authority and delegation chains.
3. Capability-based access and revocation.
4. Tool discovery, registry integrity, and schema validation.
5. Prompt and indirect prompt injection.
6. Untrusted context and memory isolation.
7. Durable execution, checkpoints, replay, and recovery.
8. Cancellation, termination, and side-effect control.
9. Human approval and action binding.
10. Multi-agent handoffs and inter-agent trust.
11. Runtime isolation and resource quotas.
12. Agent trajectory and task-completion evaluation.
13. Model routing, provider failover, and response normalisation.
14. Agent observability and cost attribution.
15. Skill and agent supply-chain security.
16. Behavioural drift and continuous evaluation.

Prompts are not security boundaries. Enforce permissions and policy outside the model.

## 12. Context and knowledge infrastructure assurance

Where a system uses retrieval, memory, context stores, or knowledge graphs, assess:

- Entity resolution and entity linking.
- Relationship extraction and graph integrity.
- Source provenance and lineage.
- Temporal validity and freshness.
- Conflict detection and resolution.
- Incremental updates and invalidation.
- Versioning and reproducibility.
- Retrieval precision and recall.
- Ranking and relevance calibration.
- Cross-tenant isolation.
- Deletion propagation.
- Synchronisation and recovery.
- Context assembly, compression, and token budgets.
- Grounding and citation fidelity.
- Poisoning and contamination resistance.

Do not assume vector search, a graph database, or a particular storage technology is required. Test the system's actual architecture and promises.

## 13. Developer platform and interoperability assurance

Where applicable, assess:

- API and schema compatibility.
- SDK correctness and release parity.
- CLI safety and usability.
- Coding-agent compatibility.
- MCP client and server security.
- A2A or other agent protocol applicability.
- Capability discovery.
- Authentication and delegated identity.
- Connector lifecycle and version drift.
- Provider abstraction and substitution.
- Local development reproducibility.
- Deprecation and migration safety.
- Usage attribution and observable failure handling.

Protocol support must be verified against the actual protocol version and implementation, not inferred from a product label.

## 14. Economics and operational sustainability

Where applicable, assess:

- Usage metering integrity.
- Per-user, tenant, agent, task, and provider attribution.
- Quotas and concurrency limits.
- Budget enforcement under parallel execution.
- Billing and entitlement correctness.
- Cost per successful task.
- Provider price and quota changes.
- Retry and failure cost amplification.
- Storage and data-retention costs.
- Unit economics and gross margin.
- Vendor exit and portability.
- Resource efficiency and environmental impact where material.

## 15. Standards and research governance

UECS must maintain a source register with:

- Source name and owner.
- Official URL.
- Version or publication date.
- Status: final, draft, beta, living documentation, or superseded.
- Date last checked.
- UECS domains and tests informed.
- Specific claims supported.
- Known applicability limits.

Prioritise primary sources: standards bodies, official protocol specifications, NIST, IETF, OWASP, CNCF, OpenTelemetry, official vendor engineering documentation, and relevant peer-reviewed research.

A mapping to a framework does not establish compliance or certification. Drafts must be labelled as drafts. Recheck living documentation before making current-version claims.

## 16. Tooling architecture

The existing repository scripts and CI should be evolved incrementally.

Proposed capabilities:

1. Catalogue parser and schema validator.
2. Stable test-ID and reference validator.
3. Concept-to-requirement-to-test mapping validator.
4. Applicability and risk-profile selector.
5. Sign-off generator.
6. Evidence manifest validator.
7. Source-register freshness checker.
8. Evaluation harness and result recorder.
9. Report generator.
10. Package and compatibility validator.

Tooling must be deterministic where possible, safe by default, read-only when auditing external projects, and explicit about what it did not inspect.

Do not add dependencies without a demonstrated need. Prefer the existing Python standard-library approach unless a justified technical requirement proves otherwise.

## 17. Migration from UECS 1.6

Migration must be additive and traceable.

### Stage 1 — Freeze and verify the baseline

Record the exact source commit, catalogue, test IDs, category counts, templates, scripts, CI, and evaluation fixtures.

### Stage 2 — Reconcile existing development

Review the existing `claude/uecs-v2` branch against `main`. It contains a 264-test / 13-category catalogue and additional scripts and reviewer guides. Reconcile this work before treating it as the 2.0 starting point.

### Stage 3 — Introduce the 2.0 architecture

Add the taxonomy, canonical record model, traceability model, evidence schema, maturity model, and scoring rules without deleting existing material.

### Stage 4 — Map existing tests

Map every retained test to domains, concepts, requirements, and evidence expectations. Record unmapped tests and uncovered requirements.

### Stage 5 — Expand selectively

Add new tests only for material uncovered risks or requirements. Keep IDs stable and validate catalogue counts mechanically.

### Stage 6 — Evolve tooling

Update validators, sign-off generation, source checks, evaluation fixtures, and package checks in small verified changes.

### Stage 7 — Compatibility and release

Publish a migration guide, preserve historical IDs, explain status and severity mapping, validate old workflows, and clearly version the 2.0 standard.

## 18. Governance and change control

Every proposed standard change should include:

- Change ID and author.
- Motivation and evidence.
- Affected domains and tests.
- Compatibility impact.
- Source references.
- Security and safety implications.
- Proposed version impact.
- Review outcome.
- Approval record.

Changes to test meaning, applicability, severity, stop-ship rules, or sign-off requirements require explicit review. Do not silently weaken existing safeguards.

## 19. Release gates

A UECS 2.0 release candidate should not be declared ready until:

1. The standard and schema are internally consistent.
2. Every test ID is unique and referenced correctly.
3. Catalogue counts match all generated artefacts.
4. Concept and requirement mappings validate.
5. Sign-off generation is reproducible.
6. Evidence records distinguish implementation from verification.
7. Critical-failure overrides work as specified.
8. Evaluation cases are executable and results are labelled honestly.
9. Compatibility and migration documentation is complete.
10. Independent review has examined the standard's coverage and limitations.

A passing documentation validator does not prove the standard is complete or that every test is effective.

## 20. Open design decisions

The following require explicit design review before implementation:

1. Canonical machine-readable schema format for tests and evidence.
2. Whether concept and requirement IDs use one namespace or separate namespaces.
3. Risk scoring scales and calibration method.
4. How independent assurance is represented without implying certification.
5. How evidence is stored, redacted, and referenced securely.
6. How test versions and historical results are retained.
7. How cross-domain tests are represented without duplication.
8. How agent evaluation reproducibility is handled across model/provider changes.
9. Which new test families are mandatory at each risk profile.
10. How sustainability assurance is scoped for different system types.

## 21. Non-goals

UECS 2.0 does not:

- Require every project to use every technology or pattern in the knowledge catalogue.
- Guarantee security, legal compliance, or production readiness.
- Replace qualified legal, privacy, safety, or domain-specific review.
- Treat a clean scanner as proof of security.
- Treat documentation as proof of implementation.
- Treat implementation as proof of verification.
- Treat staging success as production proof.
- Require a single cloud, model, database, orchestration engine, or vendor.
- Mandate microservices, Kubernetes, vector databases, or multi-agent systems.
- Define CLEAVE's product architecture.

## 22. Initial acceptance criteria for this specification

This architecture document is acceptable as a draft foundation when:

- Universal scope and vendor neutrality are explicit.
- Existing UECS 1.6 strengths are preserved.
- The 460 concepts remain a stable reference baseline.
- Concept-to-requirement-to-test-to-evidence traceability is defined.
- Test records and evidence records have required fields.
- Execution status and implementation maturity are separate.
- Risk selection and non-compensable critical failures are defined.
- Agent-native, context, developer-platform, and economics assurance are included.
- Migration and compatibility are addressed.
- Open decisions and non-goals are explicit.

**Document status:** Draft proposal for review. No claim is made that the proposed UECS 2.0 mechanisms have been implemented, tested, independently reviewed, or released.

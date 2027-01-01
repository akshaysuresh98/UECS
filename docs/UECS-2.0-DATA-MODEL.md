# UECS 2.0 machine-readable data model

## Files

- `schemas/uecs-2.0-assurance-record.schema.json`: JSON Schema Draft 2020-12 for a complete assessment record.
- `examples/uecs-2.0-assurance-record.example.json`: illustrative record showing the core relationships.

## Design goals

The model separates the standard's knowledge catalogue from an individual assessment. A concept can exist in the standard without being applicable to a particular project. Requirements and controls are selected for an assessment; tests are executed against a defined system and environment; evidence supports the recorded result; findings capture unmet requirements; decisions record accountable outcomes.

The schema is vendor-neutral and uses stable string identifiers. Existing UECS test IDs such as `SEC-04` can be retained in the `id` field. New UECS-native concepts and requirements use separate namespaces. `legacyId` and `legacyId`-style fields provide migration hooks where applicable.

## Canonical entities

| Entity | Purpose | Identifier examples |
|---|---|---|
| Domain | Assurance classification | `DOM-SECURITY` |
| Concept | Engineering knowledge item | `UECS-C-0001` |
| Requirement | Testable expected property | `REQ-AUTH-001` |
| Control | Mechanism or process addressing a requirement | `CTL-AUTH-001` |
| Test | Verification procedure | `SEC-04` |
| Evidence | Supporting artefact or observation | `EVD-AUTH-001` |
| Finding | Recorded gap or failure | `FND-SEC-001` |
| Decision | Approval, exception, or risk acceptance | `DEC-REL-001` |
| Source | Standards or research reference | `SRC-OWASP-ASVS` |

## Relationship model

The intended assurance chain is:

`Concept → Requirement → Control → Test → Evidence → Finding → Decision`

The `mappings` collection makes relationships explicit and supports many-to-many traceability. Entity-local reference arrays provide convenient access to related records. Implementations must validate that every referenced ID exists and that relationship endpoints have compatible types; JSON Schema alone cannot enforce cross-record referential integrity.

## Important distinctions

### Execution status

- `pass`: the test ran and its acceptance criteria were met.
- `fail`: the test ran and found a failure.
- `blocked`: authority, access, or a prerequisite prevented execution.
- `not_tested`: the test was not run.
- `not_applicable`: the test does not apply; provide a rationale.

### Implementation maturity

- `not_assessed`
- `missing`
- `partial`
- `implemented`
- `verified`
- `production_proven`

Maturity describes a control's state, not the result of a test. A control can be implemented while its test remains not tested.

### Evidence confidence

- `low`
- `moderate`
- `high`
- `independent`

Confidence describes evidence strength. It does not change PASS/FAIL status and cannot erase a critical failure.

## Identifier and version rules

1. IDs are stable and must not be reused for a different meaning.
2. Existing UECS test IDs remain unchanged during migration.
3. A changed test procedure receives a version increment and a documented change record.
4. If a test is split or retired, preserve an explicit mapping from the old ID to successor IDs.
5. The schema version describes record structure; the standard version describes UECS requirements and methodology. They are independent.
6. Use UTC RFC 3339 timestamps for time fields.
7. Store large or sensitive evidence externally and reference it through a secure location. Do not embed secrets or unnecessary personal data.
8. Unknown extension fields belong under `extensions`, preferably namespaced. Extensions must not redefine core field semantics.

## Validation layers

Validation must occur at more than one level:

1. **Syntax:** valid JSON.
2. **Schema:** conforms to JSON Schema Draft 2020-12.
3. **Referential integrity:** all IDs referenced by other records exist.
4. **Semantic integrity:** relationship types, applicability, and status/rationale combinations make sense.
5. **Assurance policy:** required tests are executed; critical failures trigger non-compensable gates; exceptions are authorised and time-bounded.
6. **Evidence integrity:** evidence is current, attributable, appropriately classified, and relevant to the exact system version and environment.
7. **Reproducibility:** test procedures, tool versions, execution conditions, and results are recorded sufficiently to repeat the assessment.

A schema-valid record is structurally valid only. It is not proof that the assessment is correct, complete, or safe.

## Initial implementation boundary

This first schema is a foundation, not the final ontology. It intentionally does not yet define:
- a normative numeric risk-scoring algorithm;
- a complete catalogue of all 460 concepts;
- the final 2.0 test catalogue;
- cryptographic evidence signing or attestation;
- a certification or conformance claim;
- a universal source-of-truth registry service.

These require separate design decisions and validation. The example record is illustrative and is not evidence from a real system.

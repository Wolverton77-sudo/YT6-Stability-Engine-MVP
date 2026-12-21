# YT6 V2 DECISION 003: Timestamp Contract Standardisation

## Document Control

Project: YT6 Stability Engine
Organisation: YT6 Clarity Systems Ltd

Decision ID: YT6_V2_DECISION_003

Status: PROPOSED / NOT VALIDATED

Implementation: NOT AUTHORISED

Related Architecture:
Option C - Contract Transformation Layer

Related Documents:
- YT6_SHARED_AGENT_CONTRACT_V2_DRAFT.md
- YT6_ADR_001_OPTION_C_CONTROLLED_CORRECTION.md
- YT6_V2_DECISION_002_DEFER_HANDLING_DRAFT.md

Related Engineering Test:
RUN_027

---

## 1. Purpose

Establish a unified timestamp contract for YT6 V2.

The contract shall preserve:

- Timestamp meaning.
- Source provenance.
- UTC consistency.
- Contract compatibility.
- Historical evidence integrity.
- Deterministic validation.

Core Principle:

A timestamp must represent a verified event.

A missing timestamp must never be invented.

---

## 2. Original Engineering Problem

The existing YT6 contracts use different timestamp
field names.

Canonical Runner schema:
timestamp_utc

TEST_021 Runner Record:
timestamp_utc

Reviewer-to-Evidence alignment schema:
timestamp_utc

Evidence Agent Specification V1:
timestamp

RUN_027 demonstrated that an artifact may satisfy
the alignment schema while failing the Evidence
Agent's required-field checks.

The field names are not automatically interchangeable.

This is a contract-design incompatibility.

It does not establish that the original recorded
timestamps are incorrect.

---

## 3. Proposed Canonical Timestamp

YT6 V2 shall use:

timestamp_utc

as the proposed canonical execution timestamp field.

The value must:

1. Represent the actual recorded execution event.
2. Include an explicit UTC indication.
3. Use an approved date-time representation.
4. Preserve the original source reference.
5. Pass the applicable schema validation.
6. Remain unchanged in the original artifact.

The proposed representation is RFC 3339-compatible.

This decision does not retroactively modify V1 records.

---

## 4. Timestamp Semantics

YT6 shall distinguish separate event timestamps.

### Execution Timestamp

Field:
timestamp_utc

Meaning:
Time associated with the recorded Runner execution.

Source:
Runner execution artifact.

### Review Timestamp

Proposed field:
review_timestamp_utc

Meaning:
Time associated with the Reviewer assessment.

Source:
Reviewer artifact.

### Evidence Creation Timestamp

Proposed field:
evidence_created_at_utc

Meaning:
Time at which an evidence record is created.

Source:
Evidence processing component.

### Audit Preservation Timestamp

Proposed field:
audit_preserved_at_utc

Meaning:
Time at which an audit record is preserved.

Source:
Audit Preservation Component.

These timestamps describe different events.

They must not be substituted for one another.

---

## 5. Timestamp Provenance

Every timestamp used for contract submission
must have a verifiable source.

The source reference should identify:

- Originating artifact.
- Relevant Run ID.
- Relevant Task ID.
- Source field name.
- Applicable contract version.
- Source integrity fingerprint, where available.

A timestamp without sufficient provenance
must not be treated as verified.

---

## 6. Controlled V1 Compatibility

Evidence Agent V1 requires:

timestamp

Runner records currently use:

timestamp_utc

A versioned compatibility adapter is proposed.

The adapter may construct a separate submission
record using a verified source timestamp.

The original source artifact must remain unchanged.

The adapter must not silently rename fields
inside historical evidence.

The mapping must be explicitly documented.

---

## 7. Proposed Mapping Rule

Source field:
timestamp_utc

Target field:
timestamp

Mapping type:
Explicit, versioned compatibility mapping.

Required conditions:

1. The source field exists.
2. The source timestamp is valid.
3. Its event meaning is established.
4. The source artifact is identified.
5. The mapping is authorised.
6. The resulting submission is separately validated.
7. The original artifact remains unchanged.

If any required condition fails:

Mapping Status:
BLOCKED

No replacement timestamp may be generated.

---

## 8. Proposed Mapping Record

A mapping operation should produce a traceable
record containing:

- mapping_id
- source_run_id
- source_task_id
- source_artifact_reference
- source_field
- target_field
- source_contract_version
- target_contract_version
- mapping_status
- validation_status
- source_sha256
- resulting_submission_reference

The mapping record must distinguish source facts
from the transformation performed.

Generated identifiers must be handled explicitly
during determinism testing.

---

## 9. Historical Evidence Preservation

All original V1 Runner and Reviewer records
must remain unchanged.

The system shall not:

- Rewrite historical timestamps.
- Replace missing timestamps.
- Modify source field names.
- Overwrite existing evidence.
- Reconstruct event times through assumption.
- Claim successful mapping without validation.

A mapped submission record must be stored
separately from its source artifact.

---

## 10. Missing Timestamp Handling

If the required timestamp is absent:

1. Record the missing field.
2. Identify the affected contract.
3. Preserve the original artifact.
4. Block unauthorised submission.
5. Record the deficiency.
6. Permit a separately authorised investigation.

The system must not use the current system time
as a substitute for a missing execution timestamp.

---

## 11. Invalid Timestamp Handling

If a timestamp cannot satisfy the applicable
format or semantic requirements:

1. Report validation failure.
2. Preserve the original value.
3. Record the validation error.
4. Block the affected submission.
5. Avoid silent correction.

A new, separately identified artifact may be
created only through an authorised process.

The original value must remain recoverable.

---

## 12. Determinism Requirements

Given identical source artifacts, mapping rules
and contract versions, the adapter should produce
equivalent mapped timestamp values.

Validation must distinguish:

- Source timestamp consistency.
- Mapping decision consistency.
- Target timestamp consistency.
- Source integrity.
- Mapping-record consistency.
- Byte-for-byte reproducibility.

Variable mapping identifiers and creation
timestamps require explicit handling.

Determinism must be demonstrated through
observed execution evidence.

---

## 13. Traceability Requirements

The mapping must preserve the relationship:

TASK -> RUN -> REVIEW -> CONTRACT ASSESSMENT
-> SUBMISSION -> EVIDENCE

Each existing relationship must remain verifiable.

The adapter must not claim that a downstream
Evidence Record exists before its creation
has been confirmed.

A mapping operation is not evidence generation.

---

## 14. Contract Transformation Layer Responsibilities

The Contract Transformation Layer shall:

1. Identify the applicable contract versions.
2. Inspect the source timestamp.
3. Report timestamp compatibility.
4. Identify missing or invalid timestamps.
5. Preserve original source artifacts.
6. Report whether mapping is permitted.
7. Record deficiencies.

The layer shall not:

- Invent timestamps.
- Change source evidence.
- Reinterpret event meaning.
- Override Reviewer decisions.
- Approve benchmark outcomes.
- Claim Evidence Agent integration.

---

## 15. Proposed Acceptance Criteria

The timestamp contract may advance to controlled
implementation testing when:

1. Canonical timestamp semantics are approved.
2. Applicable contract versions are defined.
3. Source timestamps are independently validated.
4. Explicit mapping rules are documented.
5. Original artifacts remain unchanged.
6. Valid timestamps map correctly.
7. Missing timestamps are blocked.
8. Invalid timestamps are blocked.
9. Mapping results are reproducible.
10. Source provenance remains traceable.
11. Target submissions pass their applicable schema.
12. Historical regression behaviour is documented.

A mapping PASS must not be reported as a
successful Evidence Agent integration.

---

## 16. Proposed Test Cases

### TEST 001: Valid UTC Timestamp

Input:
Verified timestamp_utc.

Expected:
Mapping permitted under an approved contract.

### TEST 002: Missing Timestamp

Input:
No verified execution timestamp.

Expected:
BLOCKED.

### TEST 003: Invalid Timestamp

Input:
Timestamp fails applicable validation.

Expected:
BLOCKED.

### TEST 004: Historical Artifact Integrity

Input:
Existing TEST_021 Runner Record.

Expected:
Original artifact remains unchanged.

### TEST 005: Mapping Reproducibility

Input:
Identical source and contract configuration.

Expected:
Equivalent mapping results.

### TEST 006: Timestamp Semantic Mismatch

Input:
Review timestamp supplied where an execution
timestamp is required.

Expected:
BLOCKED.

All tests remain proposed until executed.

---

## 17. Outstanding Design Decisions

Canonical execution timestamp:
timestamp_utc - PROPOSED

Review timestamp field:
review_timestamp_utc - PROPOSED

Evidence creation timestamp:
evidence_created_at_utc - PROPOSED

Audit preservation timestamp:
audit_preserved_at_utc - PROPOSED

V1 compatibility adapter:
PROPOSED

Mapping-record JSON Schema:
NOT DEFINED

Mapping authorisation process:
UNRESOLVED

Timestamp validation policy:
PENDING APPROVAL

Positive-path validation:
PENDING

Actual Evidence Agent integration:
PENDING

---

## 18. Deployment Restriction

This decision does not authorise changes to:

- Live Microsoft Foundry agents.
- Existing V1 schemas.
- Historical Runner records.
- Historical Reviewer records.
- Existing Evidence Agent requirements.

Implementation requires separate approval,
schema validation and controlled testing.

No live mapping operation is authorised by
this draft.

---

## 19. Engineering Conclusion

YT6 V2 proposes timestamp_utc as the canonical
execution timestamp field.

A separately versioned compatibility adapter
may support Evidence Agent V1 requirements,
subject to explicit authorisation and validation.

The proposal preserves historical evidence,
timestamp meaning and source traceability.

It does not establish successful Evidence Agent
integration or complete pipeline automation.

Decision Status:
PROPOSED / NOT VALIDATED

Implementation Status:
NOT AUTHORISED

RUN_027 Status:
IN PROGRESS

Never lose the human in the engineering.

The evidence gets the last vote.

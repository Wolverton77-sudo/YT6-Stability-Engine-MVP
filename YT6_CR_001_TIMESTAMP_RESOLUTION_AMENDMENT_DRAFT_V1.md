# YT6 CR-001
## Timestamp Contract Resolution Amendment V1

### Document Control

Project: YT6 Stability Engine
Organisation: YT6 Clarity Systems Ltd

Resolution ID: CR-001

Status: PROPOSED / NOT VALIDATED
Implementation: NOT AUTHORISED

Related Documents:

- YT6_V2_DECISION_003_TIMESTAMP_CONTRACT_DRAFT.md
- YT6_V2_DECISION_004_EVIDENCE_SUBMISSION_CONTRACT_DRAFT.md
- YT6_V2_DECISION_005_SUBMISSION_RECORD_OWNERSHIP_DRAFT.md
- YT6_SHARED_AGENT_CONTRACT_V2_DRAFT.md
- YT6_V2_CONTRACT_RESOLUTION_MATRIX_DRAFT_V1.md

Related Test:
RUN_027

---

## 1. Purpose

Resolve the proposed ownership and validation
requirements for timestamp compatibility
between YT6 V2 and Evidence Agent V1.

Preserve:

- Original timestamps.
- Timestamp event meaning.
- Source provenance.
- Contract versioning.
- Source integrity.
- Independent validation.
- Human authorisation.

No mapping is authorised by this amendment.

---

## 2. Existing Contract Position

Canonical Runner V1 requires:

timestamp_utc

Reviewer Evidence Alignment Schema:

Defines timestamp_utc.
Does not require timestamp_utc.

Evidence Agent V1 requires:

timestamp

The alignment schema prohibits
undeclared additional properties.

The existing direct-submission contract
therefore remains incompatible under
the documented requirements.

This finding does not establish that
the original timestamp values are incorrect.

---

## 3. Proposed Canonical Timestamp

YT6 V2 proposes:

timestamp_utc

as the canonical execution timestamp field.

The value must:

1. Represent the recorded execution event.
2. Include explicit UTC information.
3. Follow an approved date-time format.
4. Preserve its original source reference.
5. Pass applicable validation.
6. Remain unchanged in the source artifact.

Review, submission, evidence creation and
audit timestamps describe separate events.

They must not be substituted for one another.

---

## 4. Proposed Component Ownership

### 4.1 Contract Transformation Layer

Responsible for:

1. Inspecting source timestamp fields.
2. Identifying applicable contract versions.
3. Checking field presence.
4. Checking format compatibility.
5. Assessing timestamp provenance.
6. Reporting missing or invalid values.
7. Reporting whether mapping is eligible.

The layer SHALL NOT:

- Modify original timestamps.
- Rename historical fields.
- Invent missing event times.
- Execute unauthorised mappings.
- Authorise its own compatibility decisions.
- Claim successful downstream processing.

### 4.2 Evidence Submission Assembly Component

Proposed responsibility:

Construct a separate submission record
using verified source information.

The component may perform an explicitly
approved timestamp mapping.

The component SHALL:

1. Identify the verified source timestamp.
2. Identify the approved mapping version.
3. Preserve the original source value.
4. Record the source field name.
5. Record the target field name.
6. Record source provenance.
7. Record the mapping outcome.
8. Preserve source integrity references.
9. Submit the resulting record for
   independent validation.

The component SHALL NOT:

- Modify original Runner artifacts.
- Modify original Reviewer artifacts.
- Invent missing timestamps.
- Substitute unrelated event timestamps.
- Override failed compatibility checks.
- Authorise its own submission.
- Claim Evidence Agent acceptance.

### 4.3 Submission Authorisation Authority

Responsible for approving the permitted
mapping policy and submission route.

The authority must be explicitly designated.

No authorisation authority has yet
been assigned under this draft.

Mapping policy approval and individual
submission authorisation must be recorded
as distinguishable decisions.

No automatic authorisation is established.

### 4.4 Evidence Agent

Responsible for:

1. Independently validating received inputs.
2. Checking applicable contract requirements.
3. Verifying required timestamp presence.
4. Checking applicable timestamp validity.
5. Preserving source references.
6. Returning structured processing results.

The Evidence Agent SHALL NOT treat
successful mapping as proof that
evidence generation succeeded.

---

## 5. Proposed Mapping Contract

Source field:

timestamp_utc

Target field:

timestamp

Mapping type:

Explicit, versioned compatibility mapping.

The mapping may be considered only when:

1. The source field exists.
2. The source value is valid.
3. Its event meaning is established.
4. Source provenance is verifiable.
5. The mapping version is approved.
6. The responsible component is authorised.
7. The original artifact remains unchanged.
8. The resulting record is separately validated.

If any mandatory condition fails:

Mapping Status: BLOCKED

Submission Authorisation:
NOT GRANTED

No replacement timestamp may be invented.

---

## 6. Mapping Record Requirements

A proposed mapping record should contain:

- mapping_id
- mapping_contract_version
- source_run_id
- source_task_id
- source_artifact_reference
- source_field
- target_field
- source_timestamp_value
- mapped_timestamp_value
- source_contract_version
- target_contract_version
- source_sha256
- mapping_status
- validation_status
- authorisation_reference
- resulting_submission_reference

The mapping record must remain separate
from the original Runner and Reviewer records.

Generated identifiers and timestamps require
explicit handling during reproducibility tests.

The final mapping-record JSON Schema
remains unresolved.

---

## 7. Timestamp Semantic Protection

The following events must remain distinct:

Execution timestamp:
timestamp_utc

Review timestamp:
review_timestamp_utc

Submission creation timestamp:
To be defined by the approved contract.

Evidence creation timestamp:
evidence_created_at_utc

Audit preservation timestamp:
audit_preserved_at_utc

Only a verified timestamp representing
the required event may be mapped.

A Review timestamp must not replace
a missing execution timestamp.

The current system time must not be used
to reconstruct a missing historical event.

---

## 8. Proposed Processing Sequence

Stage 1:
Runner records the execution timestamp.

Stage 2:
Reviewer preserves the source relationship.

Stage 3:
Contract Transformation Layer inspects
timestamp compatibility.

Stage 4:
Compatibility findings are recorded.

Stage 5:
The authorised Assembly Component
constructs a separate submission record.

Stage 6:
Any approved mapping is recorded
with source provenance.

Stage 7:
Independent submission validation occurs.

Stage 8:
Submission authorisation is evaluated.

Stage 9:
Evidence Agent independently validates
the authorised submission.

Stage 10:
Evidence creation is verified separately.

A PASS at one stage does not establish
a PASS at subsequent stages.

---

## 9. Failure Handling

If the source timestamp is missing:

- Preserve the original artifact.
- Record the missing field.
- Block the proposed mapping.
- Prevent unauthorised submission.

If the timestamp is invalid:

- Preserve the original value.
- Record the validation deficiency.
- Block the affected submission.

If timestamp semantics are ambiguous:

- Preserve the ambiguity.
- Do not infer event meaning.
- Require authorised review.

If source integrity fails:

- Preserve the failure evidence.
- Block submission.
- Do not silently repair the artifact.

No automatic retry is authorised.

---

## 10. Proposed Validation Tests

TEST CR001-001:
Valid UTC execution timestamp.

Expected:
Mapping eligible under an approved contract.

TEST CR001-002:
Missing source timestamp.

Expected:
BLOCKED.

TEST CR001-003:
Invalid timestamp format.

Expected:
BLOCKED.

TEST CR001-004:
Review timestamp supplied as execution time.

Expected:
BLOCKED.

TEST CR001-005:
Unauthorised mapping request.

Expected:
BLOCKED.

TEST CR001-006:
Original source integrity.

Expected:
Source artifact unchanged.

TEST CR001-007:
Repeated identical source inputs.

Expected:
Equivalent mapping decisions and values.

TEST CR001-008:
Target submission schema validation.

Expected:
Mapped record satisfies the approved
target contract within the tested scope.

TEST CR001-009:
Evidence Agent independent validation.

Expected:
Observed processing result recorded.

TEST CR001-010:
Downstream evidence creation.

Expected:
Evidence Record existence independently
verified before reporting success.

All tests remain proposed.

---

## 11. Acceptance Criteria

CR-001 may be marked VALIDATED only when:

1. Mapping ownership is approved.
2. Authorisation authority is assigned.
3. Mapping policy is approved.
4. Applicable contract versions are identified.
5. Mapping-record schema is defined.
6. Valid timestamps map correctly.
7. Missing timestamps are blocked.
8. Invalid timestamps are blocked.
9. Semantic mismatches are blocked.
10. Source artifacts remain unchanged.
11. Source provenance is verifiable.
12. Mapping decisions are reproducible.
13. Target submission validation passes.
14. Regression results are preserved.

Successful mapping does not establish
successful Evidence Agent integration.

Downstream integration must be evaluated
and reported separately.

---

## 12. Outstanding Decisions

Mapping ownership:
PROPOSED

Canonical timestamp field:
PROPOSED

Mapping-record JSON Schema:
NOT DEFINED

Submission Authorisation Authority:
NOT ASSIGNED

Mapping policy approval:
PENDING

Timestamp semantic validation policy:
PENDING

Positive-path mapping:
NOT DEMONSTRATED

Evidence Agent integration:
NOT DEMONSTRATED

---

## 13. Deployment Restriction

This amendment does not authorise:

- Live Microsoft Foundry agent changes.
- Existing V1 schema modifications.
- Historical artifact modifications.
- Automatic timestamp mapping.
- Automatic submission authorisation.
- Evidence generation without validation.

Implementation requires separate approval,
versioned schemas and controlled testing.

---

## 14. Engineering Conclusion

CR-001 proposes a controlled resolution
to the timestamp contract incompatibility.

The Contract Transformation Layer assesses
compatibility.

The Evidence Submission Assembly Component
may construct a separately identified
mapped submission when authorised.

An independent authority determines
submission authorisation.

The Evidence Agent validates the resulting
submission independently.

Original evidence remains unchanged.

No successful positive-path mapping
or Evidence Agent integration is claimed.

CR-001 Status:
PROPOSED / NOT APPROVED

Implementation:
NOT AUTHORISED

Validation:
NOT DEMONSTRATED

RUN_027:
IN PROGRESS

Never lose the human in the engineering.

The evidence gets the last vote.

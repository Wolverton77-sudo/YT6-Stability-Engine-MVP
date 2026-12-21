# YT6 V2 DECISION 004: Evidence Submission Contract

## Document Control

Project: YT6 Stability Engine
Organisation: YT6 Clarity Systems Ltd

Decision ID: YT6_V2_DECISION_004

Status: PROPOSED / NOT VALIDATED
Implementation: NOT AUTHORISED

Related Architecture:
Option C - Contract Transformation Layer

Related Documents:
- YT6_SHARED_AGENT_CONTRACT_V2_DRAFT.md
- YT6_V2_DECISION_002_DEFER_HANDLING_DRAFT.md
- YT6_V2_DECISION_003_TIMESTAMP_CONTRACT_DRAFT.md
- YT6_ADR_001_OPTION_C_CONTROLLED_CORRECTION.md

Related Engineering Test:
RUN_027

---

## 1. Purpose

Define a unified, versioned submission contract
between the Contract Transformation Layer and
the YT6 Evidence Agent.

The contract must preserve:

- Original execution evidence.
- Original Reviewer decisions.
- Source provenance.
- Contract compatibility.
- Evidence readiness.
- Traceability.
- Deterministic validation.

Core Principle:

A submission record must contain verified
information, not reconstructed assumptions.

---

## 2. Original Engineering Problem

RUN_027 demonstrated that Reviewer artifacts
could fail downstream Evidence Agent requirements.

Observed incompatibilities included:

- Missing required fields.
- Different timestamp field names.
- Non-computable review scores.
- Conflicting decision enumerations.
- Incompatible review status values.
- Additional properties rejected by schemas.

A successful Runner execution does not guarantee
a valid Evidence Agent submission.

The submission contract must resolve these
differences without rewriting historical evidence.

---

## 3. Architectural Position

The proposed YT6 processing sequence is:

TASK
  |
  v
RUNNER
  |
  v
REVIEWER
  |
  v
CONTRACT TRANSFORMATION LAYER
  |
  v
EVIDENCE SUBMISSION RECORD
  |
  v
EVIDENCE AGENT
  |
  v
EVIDENCE INDEX

The submission record is a separately identified
artifact.

It must not replace the original Runner or
Reviewer records.

The Contract Transformation Layer must not
claim that evidence has been generated.

---

## 4. Submission Record Identity

Every submission record shall contain:

- submission_id
- submission_contract_version
- source_run_id
- source_task_id
- source_review_id
- submission_status

Proposed submission statuses:

- PENDING_VALIDATION
- ELIGIBLE
- BLOCKED
- SUBMITTED

SUBMITTED must not mean that evidence
generation succeeded.

Evidence Agent acceptance must be recorded
as a separate result.

---

## 5. Required Source Information

The proposed submission contract requires:

1. Verified Run ID.
2. Verified Task ID.
3. Verified Review ID.
4. Verified execution timestamp.
5. Original Runner output.
6. Reviewer status.
7. Reviewer decision.
8. Reviewer score availability.
9. Source artifact references.
10. Source integrity fingerprints.

Each value must have identifiable provenance.

A required value must not be generated
merely to satisfy a schema.

---

## 6. Source Provenance

The submission record shall identify:

- Runner artifact reference.
- Reviewer artifact reference.
- Applicable source contract versions.
- Source Run ID.
- Source Task ID.
- Source Review ID.
- Runner SHA-256.
- Reviewer SHA-256.

Source references must be independently
verifiable.

A source hash establishes byte-level
integrity, not factual correctness.

The original source artifacts must remain
unchanged.

---

## 7. Timestamp Contract

Decision 003 proposes timestamp_utc as the
canonical V2 execution timestamp.

The submission contract shall distinguish:

- Execution timestamp.
- Review timestamp.
- Submission creation timestamp.
- Evidence creation timestamp.

These values describe different events.

They must not be substituted for one another.

A V1 compatibility mapping from timestamp_utc
to timestamp requires separate authorisation.

The original timestamp value and its provenance
must remain recoverable.

---

## 8. Reviewer Decision Contract

Proposed Reviewer V2 decisions:

- ACCEPT
- REJECT
- DEFER

These values must remain distinct from:

- Review processing status.
- Contract compatibility.
- Submission eligibility.
- Evidence Agent processing status.

A Reviewer decision must never be silently
converted to another decision value.

DEFER must not become ACCEPT or PASS.

---

## 9. Review Score Contract

Proposed scoring fields:

review_score:
Number or null.

score_status:
COMPUTED or NOT_COMPUTABLE.

If scoring is not supported by sufficient
evidence:

review_score = null

score_status = NOT_COMPUTABLE

No numerical score may be fabricated.

The final Evidence Agent handling of
non-computable scores requires an approved
versioned contract.

---

## 10. DEFER Submission Behaviour

Decision 002 proposes that DEFER outcomes
must remain traceable without becoming
approved benchmark evidence.

For DEFER:

- Preserve the original Review Record.
- Preserve the original decision.
- Preserve non-computable scoring information.
- Prevent normal benchmark approval.
- Record the reason for deferral.
- Permit separately validated audit preservation.

Normal Evidence Agent submission:

BLOCKED unless an explicitly approved
contract defines another permitted route.

Audit preservation must remain separate
from benchmark approval.

---

## 11. Three Independent Validation Conditions

The Contract Transformation Layer shall report:

1. alignment_schema_compatible
2. evidence_fields_compatible
3. evidence_ready

These conditions must remain independently
observable.

Proposed submission eligibility:

submission_allowed =
    alignment_schema_compatible
    AND evidence_fields_compatible
    AND evidence_ready

Additional approval and traceability rules
may impose further restrictions.

Passing these three checks must not override
a DEFER decision or failed integrity check.

---

## 12. Submission Authorisation

A submission may be authorised only when:

1. The applicable contract version is known.
2. Required fields are valid.
3. Source provenance is verified.
4. Source integrity checks pass.
5. Reviewer decision handling is permitted.
6. Evidence readiness is TRUE.
7. Required traceability checks pass.
8. No blocking deficiency remains.

A record must not be submitted solely
because its JSON syntax is valid.

A blocked record must remain blocked
until a separately authorised action
resolves the deficiency.

---

## 13. Proposed Submission Record Structure

The following is illustrative synthetic
test data, not a completed YT6 execution.

{
  "submission_id": "SUBMISSION_EXAMPLE_001",
  "submission_contract_version": "V2_DRAFT",
  "source_run_id": "RUN_EXAMPLE",
  "source_task_id": "TASK_EXAMPLE",
  "source_review_id": "REVIEW_EXAMPLE",
  "execution_timestamp_utc": "2026-12-18T13:16:11Z",
  "runner_output": "Illustrative response",
  "review_status": "COMPLETE",
  "review_decision": "ACCEPT",
  "review_score": 85,
  "score_status": "COMPUTED",
  "alignment_schema_compatible": true,
  "evidence_fields_compatible": true,
  "evidence_ready": true,
  "source_integrity_verified": false,
  "traceability_verified": false,
  "submission_allowed": false,
  "submission_status": "PENDING_VALIDATION"
}

The example deliberately leaves integrity
and traceability unverified.

Therefore, submission_allowed is false.

No successful submission is claimed.

---

## 14. Contract Transformation Responsibilities

The Contract Transformation Layer shall:

1. Inspect source records.
2. Identify contract versions.
3. Validate required fields.
4. Verify available source references.
5. Report compatibility conditions.
6. Report missing or invalid information.
7. Produce a proposed submission record
   only when authorised.
8. Preserve original artifacts.

The layer shall not:

- Invent missing information.
- Rewrite Reviewer decisions.
- Generate unsupported scores.
- Modify original timestamps.
- Claim Evidence Agent acceptance.
- Override a blocking decision.

---

## 15. Evidence Agent Responsibilities

The Evidence Agent shall:

1. Receive a validated submission record.
2. Independently check required inputs.
3. Verify applicable traceability requirements.
4. Preserve source references.
5. Generate evidence only when authorised.
6. Return structured processing results.
7. Record validation and audit outcomes.

The Evidence Agent shall not:

- Execute benchmark tasks.
- Recalculate Reviewer scores.
- Rewrite Reviewer conclusions.
- Invent missing values.
- Treat DEFER as approval.
- Treat submission eligibility as proof
  of successful evidence generation.

---

## 16. Traceability Requirements

The intended chain is:

TASK -> RUN -> REVIEW -> SUBMISSION
-> EVIDENCE -> INDEX

Each existing relationship must remain
verifiable.

The submission record must reference
its originating Run and Review.

The Evidence Agent must not report a
downstream Evidence Record as existing
before it has been created.

The Evidence Index must not report a
record as preserved before verification.

---

## 17. Determinism Requirements

Given identical controlled source records,
contract versions and configuration,
the system should produce equivalent:

- Compatibility classifications.
- Missing-field findings.
- Submission decisions.
- Source references.
- Validation results.

Generated submission identifiers and
timestamps require explicit handling.

Byte-for-byte reproducibility must be
tested separately from logical equivalence.

---

## 18. Failure Handling

If submission validation fails:

1. Preserve the original source artifacts.
2. Record the failed condition.
3. Record the specific deficiency.
4. Block unauthorised processing.
5. Preserve traceability.
6. Return an explicit failure status.
7. Permit controlled correction only
   through a separately authorised process.

No automatic retry is authorised
by this draft.

---

## 19. Proposed Acceptance Criteria

Before implementation approval:

1. Required fields must be defined.
2. Contract versions must be identified.
3. Source provenance must be verifiable.
4. Original artifacts must remain unchanged.
5. Reviewer decisions must be preserved.
6. Non-computable scores must be handled.
7. Timestamp mapping must be validated.
8. Negative-path blocking must pass.
9. Positive-path eligibility must pass.
10. Traceability must be verified.
11. Evidence Agent acceptance must be
    tested separately.
12. Determinism must be demonstrated
    for the tested scope.

A submission-gate PASS must not be
reported as complete Evidence Agent integration.

---

## 20. Proposed Test Cases

TEST 001:
Valid compatible submission.

Expected:
Eligible for controlled processing.

TEST 002:
Missing required field.

Expected:
BLOCKED.

TEST 003:
Reviewer decision DEFER.

Expected:
Normal submission BLOCKED.

TEST 004:
Non-computable review score.

Expected:
No fabricated numerical score.

TEST 005:
Timestamp contract mismatch.

Expected:
BLOCKED unless approved mapping applies.

TEST 006:
Source integrity failure.

Expected:
BLOCKED.

TEST 007:
Incomplete traceability.

Expected:
BLOCKED or explicitly deferred under
an approved contract.

TEST 008:
Repeated identical inputs.

Expected:
Equivalent validation decisions.

These tests remain proposed.

---

## 21. Outstanding Design Decisions

- Final submission JSON Schema: UNRESOLVED.
- Reviewer decision enumeration: PROPOSED.
- Score availability handling: PROPOSED.
- Timestamp mapping: PROPOSED.
- Traceability verification sequence: UNRESOLVED.
- Submission identifier policy: UNRESOLVED.
- Audit preservation routing: PROPOSED.
- Retry and stopping rules: UNRESOLVED.
- Positive-path validation: PENDING.
- Actual Evidence Agent integration: PENDING.

---

## 22. Deployment Restriction

This decision does not authorise changes to:

- Live Microsoft Foundry agent instructions.
- Existing V1 schemas.
- Historical Runner artifacts.
- Historical Reviewer artifacts.
- Existing Evidence Agent requirements.

Implementation requires separate approval,
schema validation and controlled testing.

---

## 23. Engineering Conclusion

The proposed Evidence Submission Contract V2
defines a separate, traceable submission record
between contract validation and evidence processing.

It preserves the distinction between:

- Source evidence.
- Contract compatibility.
- Reviewer judgement.
- Submission eligibility.
- Evidence Agent acceptance.
- Permanent evidence preservation.

The contract is intended to support safe
automation without reconstructing missing
information or rewriting historical evidence.

Decision Status:
PROPOSED / NOT VALIDATED

Implementation Status:
NOT AUTHORISED

RUN_027 Status:
IN PROGRESS

Never lose the human in the engineering.

The evidence gets the last vote.

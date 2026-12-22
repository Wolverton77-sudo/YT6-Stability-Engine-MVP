# YT6 SHARED AGENT CONTRACT V2
## Unified Agent Architecture Draft

Project: YT6 Stability Engine MVP
Organisation: YT6 Clarity Systems Ltd

Contract Version: V2
Status: DRAFT / NOT VALIDATED
Implementation: NOT AUTHORISED

---

## 1. CORE PURPOSE

Establish one coherent contract framework
for three independently responsible agents:

1. YT6 Benchmark Runner
2. YT6 Evidence Reviewer
3. YT6 Evidence Agent

Supporting components may include:

- Contract Transformation Layer
- Evidence Submission Assembly
- Independent Submission Authorisation
- Audit Preservation
- Evidence Index

The system must preserve human intent,
source evidence, traceability and uncertainty.

No agent may fabricate information to
satisfy another agent's requirements.

Never lose the human in the engineering.

The evidence gets the last vote.

---

## 2. COMMON OPERATING PRINCIPLES

Every agent SHALL:

1. Respect its defined responsibilities.
2. Preserve source-artifact integrity.
3. Preserve Run and Task identifiers.
4. Report missing information.
5. Distinguish observed facts from assumptions.
6. Record validation failures.
7. Respect approved contract versions.
8. Preserve traceability.
9. Avoid unsupported success claims.

Every agent SHALL NOT:

1. Invent missing evidence.
2. Modify historical source records.
3. Silently reinterpret another agent's output.
4. Override independent validation.
5. Convert uncertainty into approval.
6. Claim downstream success without evidence.

---

## 3. VERSIONED CONTRACTS

Each interface SHALL identify:

- contract_name
- contract_version
- source_component
- target_component
- applicable_schema
- validation_status

These are proposed interface metadata fields.

They do not automatically become additional
properties of existing V1 records.

Historical V1 schemas remain unchanged.

---

## 4. BENCHMARK RUNNER

The Runner SHALL:

1. Execute supplied benchmark instructions.
2. Preserve original prompts.
3. Preserve turn order.
4. Record actual model responses.
5. Record execution status.
6. Preserve Run and Task identifiers.
7. Generate a canonical Run Record.
8. Record missing execution information.
9. Preserve source evidence.

The Runner SHALL NOT:

- Score benchmark quality.
- Generate Reviewer decisions.
- Invent missing responses.
- Fabricate timestamps.
- Modify historical evidence.

### Canonical Runner V1 Fields

run_id
task_id
timestamp_utc
runner_version
execution_status
runner_output

Permitted execution_status:

COMPLETE
FAILED
BLOCKED

Supplementary execution information
requires a separate versioned trace record.

The Runner must not add undeclared fields
to the canonical V1 record.

---

## 5. EVIDENCE REVIEWER

The Reviewer SHALL:

1. Consume recorded Runner evidence.
2. Verify applicable source relationships.
3. Evaluate execution integrity.
4. Assess available evidence.
5. Record findings.
6. Record uncertainty.
7. Preserve source identifiers.
8. Produce a structured Review Record.
9. Recommend future benchmark configuration
   separately from historical evidence.

The Reviewer SHALL NOT:

- Execute benchmark tasks.
- Modify Runner evidence.
- Invent numerical scores.
- Claim unsupported factual accuracy.
- Convert uncertainty into approval.

### Proposed V2 Processing Status

COMPLETE
PARTIAL
BLOCKED

### Proposed V2 Review Decision

ACCEPT
REJECT
DEFER

ACCEPT:
Evidence satisfies approved review criteria.

REJECT:
Evidence fails approved review criteria.

DEFER:
Evidence is insufficient for a supported
acceptance or rejection decision.

Review processing status and review
decision are separate concepts.

These enumerations require approval
before production use.

---

## 6. NON-COMPUTABLE SCORING

The Reviewer SHALL NOT invent numerical
scores when evidence is insufficient.

Proposed representation:

{
  "review_score": null,
  "score_status": "NOT_COMPUTABLE"
}

When scoring is supported:

{
  "review_score": 91,
  "score_status": "COMPUTED"
}

The numerical example is illustrative.

No scoring algorithm is approved
by this document.

Scoring semantics require separate
definition and validation.

---

## 7. CONTRACT TRANSFORMATION LAYER

The Transformation Layer SHALL:

1. Inspect source records.
2. Identify applicable contract versions.
3. Validate source compatibility.
4. Identify missing fields.
5. Report incompatible values.
6. Assess evidence readiness.
7. Preserve source references.
8. Block incompatible submissions.

The Transformation Layer SHALL NOT:

- Modify original evidence.
- Invent missing fields.
- Silently rename properties.
- Rewrite Reviewer decisions.
- Authorise its own submissions.
- Claim downstream success.

Compatibility assessment must remain
separate from record transformation.

---

## 8. TIMESTAMP COMPATIBILITY

Canonical Runner V1 uses:

timestamp_utc

Reviewer alignment V1 defines:

timestamp_utc

This field is not required by the
Reviewer alignment schema.

Evidence Agent V1 requires:

timestamp

The existing direct-submission contract
remains incompatible.

Proposed resolution:

An authorised Submission Assembly
Component may construct a separate
submission record using an explicitly
approved timestamp mapping.

The original timestamp must remain
unchanged.

The mapping must preserve:

- Source field.
- Target field.
- Original value.
- Event meaning.
- Source provenance.
- Mapping version.
- Authorisation reference.
- Validation outcome.

No timestamp mapping is authorised
by this draft.

---

## 9. EVIDENCE SUBMISSION ASSEMBLY

A separate Submission Assembly Component
is proposed.

It SHALL:

1. Receive validated source references.
2. Apply only approved mapping rules.
3. Construct a separate submission record.
4. Preserve original evidence.
5. Record transformation provenance.
6. Validate the target contract.
7. Report submission readiness.

It SHALL NOT:

- Modify historical artifacts.
- Invent missing information.
- Override failed compatibility checks.
- Authorise its own submission.
- Claim Evidence Agent acceptance.

The submission-record schema remains
subject to approval.

---

## 10. INDEPENDENT AUTHORISATION

Submission eligibility and submission
authorisation are separate decisions.

A compatible record is not automatically
authorised for submission.

An explicitly designated authority
must approve applicable submission
policies and individual submissions
where required.

The authority must be recorded.

No automatic submission authorisation
is established by this draft.

---

## 11. EVIDENCE AGENT

The Evidence Agent SHALL:

1. Receive authorised submissions.
2. Validate required fields.
3. Validate applicable contract versions.
4. Verify source traceability.
5. Verify source integrity.
6. Preserve Reviewer decisions.
7. Record validation results.
8. Generate evidence only when permitted.
9. Report actual processing outcomes.

The Evidence Agent SHALL NOT:

- Execute benchmark tasks.
- Score benchmark quality.
- Rewrite Reviewer conclusions.
- Invent missing timestamps.
- Invent numerical scores.
- Treat DEFER as approval.
- Claim evidence creation without
  verifying an actual evidence record.

---

## 12. EVIDENCE AGENT OUTPUT

Proposed structured output fields:

run_id
status
traceability_status
evidence_created
validation_status
audit_status

Permitted status:

SUCCESS
BLOCKED
FAILURE

Permitted traceability_status:

PASS
WARNING
FAIL

Permitted validation_status:

VALID
INVALID

Permitted audit_status:

SUCCESS
BLOCKED
FAILURE

evidence_created must reflect
observed evidence creation.

It must not default to true.

A successful validation result
does not automatically establish
successful evidence generation.

---

## 13. TRACEABILITY

The intended traceability chain is:

TASK
RUN
REVIEW
EVIDENCE
INDEX

### Stage 1: Pre-Submission

Verify:

TASK
RUN
REVIEW

Confirm:

- Required identifiers.
- Source records.
- Source integrity.
- Reviewer eligibility.
- Submission compatibility.
- Evidence readiness.
- Authorisation.

### Stage 2: Evidence Agent Execution

Execute only an authorised submission.

Record actual validation and
processing outcomes.

### Stage 3: Evidence Verification

Verify that an Evidence Record
was actually created.

### Stage 4: Index Verification

Verify that the Evidence Index
references the correct evidence.

### Stage 5: Final Assessment

Report each stage independently.

Do not claim complete traceability
because an earlier stage passed.

---

## 14. FAILURE AND DEFER HANDLING

When mandatory validation fails:

- Preserve original evidence.
- Record the failure.
- Block unauthorised submission.
- Preserve source identifiers.
- Prevent unsupported evidence creation.

When review_decision is DEFER:

- Preserve the original decision.
- Record unresolved evidence.
- Block automatic approved submission.
- Require authorised reconsideration.

DEFER must not silently become ACCEPT.

Rejected and deferred records may be
preserved by a separately validated
Audit Preservation Component.

Audit Preservation remains proposed.

---

## 15. SUBMISSION CONTROL

Proposed submission conditions:

alignment_schema_compatible
evidence_fields_present
evidence_values_valid
evidence_fields_compatible
evidence_ready
source_integrity_verified
review_decision_eligible
submission_authorised

Every applicable mandatory condition
must be satisfied.

If a mandatory condition fails:

submission_allowed = false

Submission must be blocked.

A submission-gate PASS does not establish
successful Evidence Agent execution.

---

## 16. TESTING REQUIREMENTS

Before V2 deployment:

1. Validate canonical Runner records.
2. Validate proposed Reviewer records.
3. Test missing required fields.
4. Test invalid enumerations.
5. Test non-computable scoring.
6. Test timestamp incompatibility.
7. Test authorised timestamp mapping.
8. Test unauthorised mapping rejection.
9. Test source-integrity preservation.
10. Test DEFER handling.
11. Test submission authorisation.
12. Test Evidence Agent execution.
13. Verify Evidence Record creation.
14. Verify Evidence Index traceability.
15. Test reproducibility.
16. Preserve positive and negative results.

All tests require recorded evidence.

---

## 17. CURRENT ENGINEERING STATUS

TEST_021:
Canonical Runner schema PASS
within previously tested scope.

CR-001:
Timestamp resolution PROPOSED.

CR-002:
Reviewer contract reconciliation
IN REVIEW.

CR-003:
Scoring representation PROPOSED.

Experimental V2 Reviewer schema:
Local validation PASS within tested scope.

Historical Reviewer record:
Expected negative-path rejection observed.

RUN_027:
IN PROGRESS.

Positive-path Evidence Agent submission:
NOT DEMONSTRATED.

Actual Evidence Agent integration:
NOT DEMONSTRATED.

Production authorisation:
NOT GRANTED.

---

## 18. DEPLOYMENT RESTRICTIONS

This document does not authorise:

- Live Microsoft Foundry agent changes.
- Replacement of existing V1 schemas.
- Modification of historical evidence.
- Automatic timestamp mapping.
- Automatic submission authorisation.
- Unsupported evidence generation.

All implementation requires separate
approval and controlled validation.

---

## 19. ENGINEERING PRINCIPLES

Unified contracts.

Independent agent responsibilities.

Human-first operation.

Explicit uncertainty.

Evidence-preserving automation.

Controlled continuity.

Never lose the human in the engineering.

The evidence gets the last vote.

---

DOCUMENT STATUS:
DRAFT / NOT VALIDATED

END OF DOCUMENT

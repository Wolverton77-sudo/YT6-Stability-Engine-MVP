# YT6 V2 DECISION 005
## Evidence Submission Record Ownership

### Document Control

Project: YT6 Stability Engine
Organisation: YT6 Clarity Systems Ltd

Decision ID: YT6_V2_DECISION_005

Status: PROPOSED / NOT VALIDATED
Implementation: NOT AUTHORISED

Related Documents:
- YT6_SHARED_AGENT_CONTRACT_V2_DRAFT.md
- YT6_V2_DECISION_004_EVIDENCE_SUBMISSION_CONTRACT_DRAFT.md
- YT6_ADR_001_OPTION_C_CONTROLLED_CORRECTION.md

Related Engineering Test:
RUN_027

---

## 1. Purpose

Define responsibility for creating, validating,
authorising and submitting Evidence Submission
Records.

Preserve separation between:

- Contract compatibility assessment.
- Submission record assembly.
- Submission authorisation.
- Evidence Agent validation.
- Evidence generation.
- Audit preservation.

---

## 2. Architectural Problem

The Contract Transformation Layer currently
performs compatibility assessment.

Decision 004 proposes a separately identified
Evidence Submission Record.

The ownership of record creation remains
unresolved.

Allowing the validation component to create
or modify evidence without explicit authority
would introduce an architectural ambiguity.

---

## 3. Proposed Decision

Introduce a separately governed component:

Evidence Submission Assembly Component

This component SHALL construct proposed
submission records from verified source information.

The Contract Transformation Layer SHALL
remain responsible for compatibility
assessment and reporting.

The Evidence Agent SHALL remain responsible
for independent downstream validation
and authorised evidence generation.

This architectural separation remains
PROPOSED and requires formal approval.

No implementation is authorised.

---

## 4. Component Responsibilities

### 4.1 Contract Transformation Layer

The Contract Transformation Layer SHALL:

1. Inspect source artifacts.
2. Evaluate contract compatibility.
3. Report missing or invalid fields.
4. Report evidence readiness.
5. Preserve source integrity.
6. Produce compatibility findings.

The Contract Transformation Layer SHALL NOT:

- Modify original evidence.
- Fabricate missing values.
- Rewrite Reviewer decisions.
- Create approved evidence records.
- Authorise its own submissions.

Compatibility assessment does not
constitute submission authorisation.

**Section 4.1 Status: PROPOSED / NOT VALIDATED**

### 4.2 Evidence Submission Assembly Component

The proposed component SHALL:

1. Receive verified source references.
2. Identify applicable contract versions.
3. Assemble a separate submission record.
4. Preserve original field values.
5. Record source provenance.
6. Record source integrity fingerprints.
7. Record unresolved deficiencies.
8. Assign a separately governed submission ID.
9. Forward the record for independent
   validation and authorisation.

The component SHALL NOT:

- Modify original Runner artifacts.
- Modify original Reviewer artifacts.
- Invent missing timestamps.
- Generate unsupported review scores.
- Convert DEFER into ACCEPT.
- Override compatibility findings.
- Claim Evidence Agent acceptance.
- Generate approved benchmark evidence.

Assembly does not establish eligibility.

**Section 4.2 Status: PROPOSED / NOT VALIDATED**

### 4.3 Submission Authorisation

Submission authorisation SHALL remain separate
from record assembly.

Authorisation requires:

1. Applicable contract version identified.
2. Required fields validated.
3. Source provenance verified.
4. Source integrity verified.
5. Reviewer decision eligible.
6. Evidence readiness confirmed.
7. Required traceability checks passed.
8. No unresolved blocking deficiency.

The accountable authorisation authority
must be explicitly designated.

No component may approve its own
unsupported submission.

No automatic submission authorisation
is approved by this draft.

**Section 4.3 Status: PROPOSED / NOT VALIDATED**

### 4.4 Evidence Agent Responsibilities

The Evidence Agent SHALL:

1. Receive an authorised submission.
2. Independently validate required inputs.
3. Verify applicable traceability.
4. Preserve original source references.
5. Generate evidence only when permitted.
6. Return structured processing results.

The Evidence Agent SHALL NOT:

- Modify original Runner evidence.
- Modify original Reviewer evidence.
- Invent missing information.
- Rewrite Reviewer decisions.
- Treat DEFER as approval.
- Treat submission eligibility as proof
  of successful evidence generation.

Evidence Agent acceptance must be
independently verified.

**Section 4.4 Status: PROPOSED / NOT VALIDATED**
---

## 5. Source Integrity

Original Runner and Reviewer artifacts
must remain unchanged.

The Evidence Submission Assembly Component
SHALL reference verified source artifacts.

Source SHA-256 fingerprints SHALL be recorded
where required by the approved contract.

A matching fingerprint establishes byte-level
integrity, not factual correctness.

Missing information must remain missing.

No component may manufacture information
to satisfy another component's requirements.

Source provenance must remain independently
verifiable.

**Section 5 Status: PROPOSED / NOT VALIDATED**

---

## 6. Timestamp Handling

The proposed canonical execution timestamp
is timestamp_utc.

Evidence Agent V1 requires timestamp.

These fields must not be silently treated
as interchangeable.

Any proposed mapping requires:

1. Explicit architectural approval.
2. Defined source and destination semantics.
3. Versioned mapping rules.
4. Verified source provenance.
5. Independent validation.
6. Regression testing.

Original timestamp values must remain
unchanged and recoverable.

No timestamp mapping is authorised
by this decision.

**Section 6 Status: PROPOSED / NOT VALIDATED**

---

## 7. DEFER Handling

A DEFER decision SHALL:

1. Preserve the original Review Record.
2. Preserve the reason for deferral.
3. Prevent automatic approved submission.
4. Remain available for authorised audit
   preservation.
5. Require a separate resolution process
   before reconsideration.

The Assembly Component SHALL NOT:

- Convert DEFER into ACCEPT.
- Invent missing review scores.
- Rewrite Reviewer conclusions.
- Treat preservation as approval.

DEFER outcomes must remain traceable.

Preservation is not approval.

**Section 7 Status: PROPOSED / NOT VALIDATED**---

## 8. Proposed Processing Sequence

Stage 1:
Runner produces execution evidence.

Stage 2:
Reviewer evaluates recorded evidence.

Stage 3:
Contract Transformation Layer reports
compatibility and deficiencies.

Stage 4:
Evidence Submission Assembly Component
constructs a separate proposed record.

Stage 5:
Independent submission validation
and authorisation occur.

Stage 6:
Evidence Agent receives an authorised
submission and validates it.

Stage 7:
Evidence generation is independently
verified.

Stage 8:
Evidence Index linkage is verified.

Each stage requires its own recorded result.

A PASS at one stage does not establish
a PASS at subsequent stages.

**Section 8 Status: PROPOSED / NOT VALIDATED**

---

## 9. Failure Handling

If required submission information is missing
or incompatible:

1. Preserve the original source artifacts.
2. Record the failed validation condition.
3. Identify the specific deficiency.
4. Block unauthorised submission.
5. Preserve source identifiers and traceability.
6. Report the applicable failure status.

The Assembly Component may produce a
diagnostic record when separately authorised.

A diagnostic record must not be confused
with an approved Evidence Submission Record.

No automatic retry is authorised by this draft.

Missing information must remain missing.

**Section 9 Status: PROPOSED / NOT VALIDATED**

---

## 10. Outstanding Decisions

The following decisions remain unresolved:

1. Submission Assembly Component schema.
2. Submission identifier allocation.
3. Accountable submission authorisation authority.
4. Timestamp mapping approval.
5. Reviewer decision eligibility rules.
6. Non-computable score handling.
7. Audit preservation routing.
8. Retry and stopping conditions.
9. Positive-path acceptance criteria.
10. Actual Evidence Agent integration.

These decisions require explicit review
before implementation authorisation.

No unresolved decision may be treated
as an approved capability.

**Section 10 Status: PROPOSED / NOT VALIDATED**

---

## 11. Acceptance Criteria

Before implementation approval:

1. Component responsibilities must be approved.
2. Submission JSON Schema must be defined.
3. Source provenance must be verifiable.
4. Original artifacts must remain unchanged.
5. Missing values must not be fabricated.
6. DEFER must remain separate from approval.
7. Negative-path tests must pass.
8. Positive-path tests must pass.
9. Submission authorisation must be independently verified.
10. Evidence Agent acceptance must be tested.
11. End-to-end traceability must be demonstrated.
12. Regression results must be recorded.

Passing a submission gate does not establish
successful Evidence Agent integration.

**Section 11 Status: PROPOSED / NOT VALIDATED**

---

## 12. Deployment Restriction

This decision does not authorise changes to:

- Live Microsoft Foundry agent instructions.
- Existing V1 schemas.
- Historical Runner records.
- Historical Reviewer records.
- Existing Evidence Agent requirements.

Implementation requires:

1. Explicit architectural approval.
2. Approved versioned schemas.
3. Controlled positive-path testing.
4. Controlled negative-path testing.
5. Source-integrity verification.
6. Documented regression results.

No live deployment is authorised
by this draft.

**Section 12 Status: PROPOSED / NOT VALIDATED**

---

## 13. Engineering Conclusion

The proposed Evidence Submission Assembly
Component separates record construction
from compatibility assessment and
submission authorisation.

The Contract Transformation Layer remains
responsible for compatibility assessment.

The Evidence Agent remains responsible
for independent validation and authorised
evidence generation.

Original Runner and Reviewer artifacts
must remain unchanged.

This proposal does not establish successful
submission, evidence generation or
end-to-end automation.

Decision Status:
PROPOSED / NOT VALIDATED

Implementation Status:
NOT AUTHORISED

RUN_027 Status:
IN PROGRESS

**Section 13 Status: PROPOSED / NOT VALIDATED**

---

## 14. Proposed RACI Responsibility Matrix

**Status: PROPOSED / NOT VALIDATED**

### 14.1 Purpose

Define responsibility and accountability
for each stage of the YT6 evidence pipeline.

Separate:

- Benchmark execution.
- Reviewer assessment.
- Contract compatibility.
- Submission record assembly.
- Submission authorisation.
- Evidence Agent processing.
- Audit preservation.

No component may authorise its own
unsupported evidence.

### 14.2 RACI Definitions

R = Responsible
Performs the activity.

A = Accountable
Owns the decision and its outcome.

C = Consulted
Provides relevant input.

I = Informed
Receives the recorded outcome.

Each activity should have one
designated accountable authority.

**RACI Status: PROPOSED / NOT VALIDATED**

### 14.3 Proposed RACI Responsibility Matrix

RACI assignments below are proposed only.

Abbreviations:

RUN = Benchmark Runner
REV = Evidence Reviewer
CTL = Contract Transformation Layer
ASM = Submission Assembly Component
AUTH = Submission Authorisation Authority
EVA = Evidence Agent
AUD = Audit Preservation Component

| Activity | RUN | REV | CTL | ASM | AUTH | EVA | AUD |
|---|---|---|---|---|---|---|---|
| Execute benchmark | R/A | I | I | I | I | I | I |
| Produce Run Record | R/A | I | I | I | I | I | I |
| Evaluate Runner evidence | C | R/A | I | I | I | I | I |
| Produce Review Record | I | R/A | I | I | I | I | I |
| Assess contract compatibility | C | C | R/A | I | I | I | I |
| Report contract deficiencies | C | C | R/A | I | I | I | I |
| Assemble submission record | C | C | C | R/A | I | I | I |
| Verify submission eligibility | I | C | R | C | A | C | I |
| Authorise submission | I | C | C | C | R/A | I | I |
| Validate received submission | I | I | C | C | I | R/A | I |
| Generate approved evidence | I | I | I | I | C | R/A | I |
| Preserve deferred records | I | C | C | I | A | I | R |
| Verify Evidence Index linkage | I | I | C | C | A | R | C |
| Approve contract changes | C | C | C | C | R/A | C | C |


### 14.4 Separation of Duties

The Contract Transformation Layer
assesses compatibility.

The Evidence Submission Assembly Component
constructs a separate submission record.

The Submission Authorisation Authority
determines whether submission is permitted.

The Evidence Agent independently validates
the received submission.

The Audit Preservation Component retains
non-approved outcomes where authorised.

Assembly is not approval.

Eligibility is not authorisation.

Authorisation is not evidence generation.

Evidence generation is not complete
traceability verification.

**Section 14.4 Status: PROPOSED / NOT VALIDATED**

### 14.5 Human Accountability

The Submission Authorisation Authority
is a proposed governance role.

Its implementation and delegation rules
remain unresolved.

Until an approved authorisation mechanism
exists, submission approval must not
be assumed.

Human oversight must remain available for:

- Unresolved ambiguity.
- DEFER outcomes.
- Architectural changes.
- Repeated validation failures.
- Unauthorised submission attempts.

No automated component may assume
human approval without recorded authority.

**Section 14.5 Status: PROPOSED / NOT VALIDATED**

### 14.6 Outstanding Governance Decisions

The following decisions remain unresolved:

1. Confirm accountable authorities.
2. Approve component responsibility boundaries.
3. Define submission authorisation credentials.
4. Define Audit Preservation ownership.
5. Define Evidence Index ownership.
6. Establish human escalation procedures.
7. Define retry and stopping limits.
8. Validate separation of duties.
9. Approve the final RACI matrix.

No governance role may be treated as
authorised solely because it appears
in the proposed RACI matrix.

**Section 14.6 Status: PROPOSED / NOT VALIDATED**

### 14.7 Engineering Status

RACI Matrix:
PROPOSED / NOT VALIDATED

Submission Assembly Component:
NOT IMPLEMENTED

Submission Authorisation Authority:
NOT ASSIGNED

Audit Preservation Component:
DRAFT / NOT VALIDATED

Evidence Index Ownership:
UNRESOLVED

Live Agent Modifications:
NOT AUTHORISED

Decision 005:
PROPOSED / NOT VALIDATED

RUN_027:
IN PROGRESS

**Section 14.7 Status: PROPOSED / NOT VALIDATED**

Never lose the human in the engineering.

The evidence gets the last vote.




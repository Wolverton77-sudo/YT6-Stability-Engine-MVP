# YT6 V2 Contract Resolution Matrix
## Engineering Decision Control Record V1

### Document Control

Project: YT6 Stability Engine
Organisation: YT6 Clarity Systems Ltd

Document ID:
YT6_V2_CONTRACT_RESOLUTION_MATRIX_DRAFT_V1

Status: DRAFT / NOT VALIDATED
Implementation: NOT AUTHORISED

Related Documents:

- YT6_SHARED_AGENT_CONTRACT_V2_DRAFT.md
- YT6_V2_DECISION_004_EVIDENCE_SUBMISSION_CONTRACT_DRAFT.md
- YT6_V2_DECISION_005_SUBMISSION_RECORD_OWNERSHIP_DRAFT.md
- YT6_V2_DECISION_004_005_RECONCILIATION_RECORD_DRAFT.md
- YT6_ADR_001_OPTION_C_CONTROLLED_CORRECTION.md

Related Engineering Tests:

- TEST_021
- RUN_025
- RUN_026
- RUN_027

Latest Reported Reconciliation Commit:
c006faf

---

## 1. Purpose

Establish a controlled resolution process
for remaining YT6 V2 contract conflicts.

For each issue, record:

1. Existing V1 requirement.
2. Proposed V2 requirement.
3. Identified incompatibility.
4. Proposed resolution.
5. Required approval.
6. Validation test.
7. Current engineering status.

No proposed resolution shall be treated
as implemented without supporting evidence.

---

## 2. Resolution Status Definitions

UNRESOLVED:
No approved resolution exists.

PROPOSED:
A candidate resolution has been documented.

APPROVED:
An accountable authority has formally
approved the resolution.

IMPLEMENTED:
The approved change has been introduced
into the relevant versioned component.

VALIDATED:
Defined acceptance tests have passed
within their recorded scope.

BLOCKED:
A mandatory prerequisite is unsatisfied.

DEFERRED:
Resolution requires further evidence
or an authorised decision.

These statuses must remain separate
from Runner execution status and
Reviewer decisions.

---

## 3. Contract Resolution Matrix

| ID | Priority | Contract Area | Existing V1 Position | Proposed V2 Position | Required Resolution | Status |
|---|---|---|---|---|---|---|
| CR-001 | P1 | Timestamp | Evidence Agent requires timestamp | Canonical timestamp_utc | Approve explicit versioned mapping | UNRESOLVED |
| CR-002 | P1 | Reviewer decisions | Existing alignment enumerations | ACCEPT, REJECT, DEFER | Approve versioned decision contract | PROPOSED |
| CR-003 | P1 | Review scores | Downstream score compatibility unresolved | Number or null with score_status | Approve scoring and null handling | PROPOSED |
| CR-004 | P1 | Submission schema | No approved V2 submission schema | Separate submission record | Define and validate JSON Schema | UNRESOLVED |
| CR-005 | P1 | Submission authorisation | No assigned authority | Independent authorisation | Assign accountable authority | UNRESOLVED |
| CR-006 | P2 | Record ownership | Transformation Layer may assemble | Separate Assembly Component | Approve component boundary | PROPOSED |
| CR-007 | P2 | Traceability | Existing links validated within limited scope | Staged verification | Approve validation sequence | PROPOSED |
| CR-008 | P2 | Evidence readiness | Separate readiness gate tested | Readiness plus authorisation | Define complete eligibility rule | PROPOSED |
| CR-009 | P2 | Audit preservation | No validated separate component | Independent audit preservation | Approve ownership and schema | UNRESOLVED |
| CR-010 | P2 | Submission identifiers | Allocation policy undefined | Versioned submission identity | Approve uniqueness policy | UNRESOLVED |
| CR-011 | P2 | Retry controls | No approved retry policy | Controlled correction and stopping | Approve limits and escalation | UNRESOLVED |
| CR-012 | P3 | Runner trace | Six-field canonical record | Separate execution trace | Define trace JSON Schema | PROPOSED |
| CR-013 | P3 | Batch Run IDs | Allocation rule unresolved | Governed Run ID allocation | Define identifier policy | UNRESOLVED |

Priority classifications are proposed
engineering recommendations.

They are not approved project priorities.

---

## 4. Required Approval and Validation Matrix

| ID | Approval Required | Proposed Validation Test | PASS Condition |
|---|---|---|---|
| CR-001 | Timestamp mapping decision | Compatible and incompatible timestamp fixtures | Correct mapping; originals unchanged |
| CR-002 | Reviewer enumeration decision | ACCEPT, REJECT, DEFER fixtures | Correct versioned decision handling |
| CR-003 | Scoring contract approval | Computable and non-computable score fixtures | No fabricated score; valid null handling |
| CR-004 | Submission schema approval | Positive and negative JSON Schema tests | Required fields and constraints enforced |
| CR-005 | Authorisation authority approval | Authorised and unauthorised submission tests | Unauthorised submission blocked |
| CR-006 | Component ownership approval | Assembly separation test | Assembly cannot authorise itself |
| CR-007 | Traceability sequence approval | Missing and complete linkage tests | Each stage independently verified |
| CR-008 | Eligibility rule approval | Compatibility and readiness combinations | All mandatory gates enforced |
| CR-009 | Audit governance approval | DEFER and REJECT preservation tests | Records preserved without approval |
| CR-010 | Identifier policy approval | Duplicate and repeated submission tests | Uniqueness and provenance preserved |
| CR-011 | Retry policy approval | Repeated failure and stopping tests | No uncontrolled retry loop |
| CR-012 | Execution trace schema approval | Canonical and supplementary trace tests | V1 record remains schema-compatible |
| CR-013 | Batch identifier policy approval | Multi-task execution tests | Run identities remain unique and traceable |

All tests remain proposed.

A test result must not be recorded
as PASS before execution evidence exists.

---

## 5. Critical Resolution Dependencies

The following decisions must be reconciled
before positive-path integration testing:

1. Timestamp representation.
2. Reviewer decision enumerations.
3. Non-computable score handling.
4. Submission JSON Schema.
5. Submission authorisation.
6. Source provenance requirements.
7. Evidence readiness conditions.
8. Traceability validation sequence.

The order of implementation remains
subject to architectural approval.

No live Foundry agent modifications
are authorised by this matrix.

---

## 6. Existing Engineering Evidence

### TEST_021

Canonical Runner schema validation:
PASS within tested scope.

Run ID:
RUN_EA85C265

Runner SHA-256:
D9BCB30A17A20DE0B7C85594F88D2B21F8F9E67EFFEC5F7A9A0BFE8B6AC5510E

Reviewer V2:
PARTIAL / DEFER

Complete Evidence Agent integration:
NOT DEMONSTRATED

### RUN_027

Four-artifact contract separation:
PASS within tested scope.

Controlled submission blocking:
PASS for four tested artifacts.

Blocked:
4

Processed:
0

Errors:
0

Positive-path submission:
NOT DEMONSTRATED

Actual Evidence Agent integration:
PENDING

These observations do not establish
universal determinism or complete
pipeline integration.

---

## 7. Source Integrity Requirements

Original Runner and Reviewer artifacts
must remain unchanged.

Any proposed submission record must
preserve identifiable source references.

Source hashes must be verified against
the actual artifacts when required.

A matching SHA-256 hash establishes
byte-level equality.

It does not establish factual correctness.

Missing evidence must remain missing.

---

## 8. Decision Approval Record

For each CR identifier, record:

Resolution ID:
[CR-XXX]

Proposed Decision:
[DESCRIPTION]

Decision Authority:
[NAME OR ROLE]

Approval Status:
[STATUS]

Approval Evidence:
[REFERENCE]

Implementation Reference:
[COMMIT OR ARTIFACT]

Validation Test:
[TEST IDENTIFIER]

Observed Result:
[RESULT]

Outstanding Limitations:
[DESCRIPTION]

Do not populate missing approvals
with assumed values.

---

## 9. Implementation Gate

Implementation may proceed only when:

1. The applicable decision is approved.
2. The relevant schema version is defined.
3. Component ownership is established.
4. Source preservation is protected.
5. Required test fixtures are available.
6. Negative-path tests are defined.
7. Positive-path tests are defined.
8. Rollback requirements are documented.

Passing these prerequisites permits
only the separately authorised work.

It does not establish integration success.

---

## 10. Validation Gate

A resolution may be marked VALIDATED only when:

1. The approved implementation is identified.
2. The relevant tests have executed.
3. Observed outputs are preserved.
4. Required assertions pass.
5. Source integrity is verified.
6. Regression behaviour is recorded.
7. Outstanding limitations are documented.

Validation applies only to the
tested implementation and inputs.

---

## 11. Outstanding Integration Milestones

The following remain pending:

1. Compatible positive-path submission.
2. Independent submission authorisation.
3. Actual Evidence Agent execution.
4. Evidence Record persistence.
5. Evidence Index verification.
6. Complete end-to-end traceability.
7. Regression validation after approved changes.

No complete automation PASS is claimed.

---

## 12. Engineering Assessment

Contract conflicts identified:
13

Contract resolutions fully approved:
NOT ESTABLISHED

V2 schemas approved:
NOT ESTABLISHED

Positive-path submission:
NOT DEMONSTRATED

Actual Evidence Agent integration:
NOT DEMONSTRATED

Shared Agent Contract V2:
DRAFT / NOT VALIDATED

Decision 004:
PROPOSED / NOT VALIDATED

Decision 005:
PROPOSED / NOT VALIDATED

Overall RUN_027:
IN PROGRESS

---

## 13. Deployment Restriction

This matrix does not authorise:

- Live Microsoft Foundry agent changes.
- Existing V1 schema modifications.
- Historical artifact modifications.
- Automatic submission approval.
- Automatic retry behaviour.
- Unsupported evidence generation.

Separate approval and observed
validation are required.

---

## 14. Final Engineering Principle

Observe the bottleneck.
Preserve what matters.
Recover with clarity.
Continue with purpose.

Never lose the human in the engineering.

The evidence gets the last vote.

**Resolution Matrix Status:
DRAFT / NOT VALIDATED**

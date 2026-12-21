# YT6 V2 DECISION 002: DEFER Handling

## Document Control

Project: YT6 Stability Engine
Organisation: YT6 Clarity Systems Ltd

Decision ID: YT6_V2_DECISION_002

Status: PROPOSED / NOT VALIDATED

Implementation: NOT AUTHORISED

Related Architecture:
Option C - Contract Transformation Layer

Related Record:
YT6_ADR_001_OPTION_C_CONTROLLED_CORRECTION.md

---

## 1. Purpose

Define how YT6 should handle a Reviewer decision
of DEFER without losing evidence or incorrectly
approving a benchmark outcome.

The decision establishes a distinction between:

- Preserving evidence.
- Approving an outcome.
- Authorising downstream processing.

Core Principle:

**Preservation is not approval.**

A Reviewer decision of DEFER must remain traceable.

The original Review Record and its supporting evidence
must be preserved without modification.

A deferred review must not be treated as an accepted
benchmark outcome.

The Evidence Agent must not invent missing scores,
rewrite Reviewer decisions, or approve an outcome
without sufficient evidence.

Further assessment must be separately recorded
and linked to the original review.

---

## 2. Engineering Problem

Reviewer V2 may legitimately return:

- review_status: PARTIAL
- review_decision: DEFER
- review_score: NOT_COMPUTABLE

These values preserve uncertainty when sufficient
evidence is unavailable.

However, existing Reviewer and Evidence Agent
contracts do not consistently support these values.

A deferred review must not be converted into an
approved outcome merely to satisfy downstream
validation requirements.

The original Review Record must remain unchanged.

---

## 3. Proposed DEFER Behaviour

When a Reviewer returns DEFER, YT6 shall:

1. Preserve the original Review Record.
2. Preserve the reason for deferral.
3. Preserve the original Run ID and Task ID.
4. Record missing or insufficient evidence.
5. Preserve NOT_COMPUTABLE scoring status.
6. Prevent benchmark outcome approval.
7. Require a separately recorded action before reassessment.

The Evidence Agent must not:

- Change DEFER to ACCEPT.
- Invent a numerical review score.
- Rewrite Reviewer conclusions.
- Treat audit preservation as benchmark approval.

These rules are proposed V2 behaviour and have
not yet been implemented or validated.

---

## 4. Audit Preservation Versus Approval

YT6 shall distinguish two separate evidence routes.

### Route A: Approved Benchmark Evidence

This route is available only when all approved
validation and submission requirements are satisfied.

A DEFER decision must not enter this route.

### Route B: Audit Preservation

This proposed route preserves deferred, rejected
and incompatible reviews for future traceability.

Audit preservation does not establish benchmark
success or approval.

The original Review Record remains authoritative.

No automatic promotion from audit evidence to
approved benchmark evidence is permitted.

Implementation of this route remains
PROPOSED / NOT VALIDATED.

---

## 5. Proposed DEFER Status Contract

When a Reviewer returns DEFER, the proposed V2
contract shall record:

- review_decision: DEFER
- review_status: PARTIAL or COMPLETE, as observed
- review_score: null
- score_status: NOT_COMPUTABLE
- approval_status: NOT_APPROVED
- submission_allowed: false
- audit_record_allowed: true, subject to validation

These fields describe separate conditions.

Audit preservation must not imply that the
benchmark outcome has been approved.

The original Reviewer decision must remain unchanged.

This status model requires versioned schema validation
before implementation.

---

## 6. Contract Validation and Routing

The Contract Transformation Layer shall assess:

1. Alignment schema compatibility.
2. Evidence Agent required-field compatibility.
3. Evidence readiness.

These results must be reported independently.

A DEFER decision must not be converted into an
approved outcome to satisfy contract validation.

If normal submission is not authorised:

- Preserve the original Review Record.
- Record the contract deficiencies.
- Block normal Evidence Agent processing.
- Consider the separate audit-preservation route.

The audit-preservation route remains a proposed
component and requires independent validation.

---

## 7. Controlled Feedback and Reassessment

A DEFER decision may lead to further assessment,
but must not automatically trigger another benchmark run.

Any follow-up action must:

1. Reference the original Review ID.
2. Identify the observed evidence deficiency.
3. State the proposed corrective action.
4. Preserve the original Review Record.
5. Produce a separately identified result.
6. Record whether the deficiency was resolved.

Repeated unsuccessful corrections must not
continue indefinitely.

A controlled stop or human review must remain available.

No automatic retry is authorised by this draft.

---

## 8. Proposed Acceptance Criteria

The DEFER handling design must demonstrate:

1. Original Review Record preserved unchanged.
2. DEFER decision preserved without conversion.
3. NOT_COMPUTABLE scoring retained.
4. Benchmark outcome approval blocked.
5. Audit preservation separately validated.
6. Source Run ID and Review ID remain traceable.
7. Further assessment produces a separately identified record.
8. Repeated unsuccessful correction triggers a controlled stop.

A successful audit-preservation test must not be
reported as successful Evidence Agent integration.

---

## 9. Final Engineering Decision

YT6 shall preserve deferred Reviewer outcomes
without treating them as approved benchmark evidence.

A DEFER decision must:

- Remain unchanged.
- Preserve the original Review Record.
- Preserve non-computable scoring information.
- Prevent unauthorised Evidence Agent submission.
- Remain traceable to the originating task and run.

Audit preservation is the preferred proposed route
for retaining deferred and incompatible outcomes.

This architecture requires further contract validation,
implementation testing and approval.

Decision Status:
PROPOSED / NOT VALIDATED

Implementation Status:
NOT AUTHORISED

RUN_027 Status:
IN PROGRESS

Never lose the human in the engineering.

The evidence gets the last vote.








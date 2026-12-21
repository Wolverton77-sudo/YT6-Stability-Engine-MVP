# YT6 Shared Agent Contract V2

## Document Control

Document: YT6_SHARED_AGENT_CONTRACT_V2_DRAFT.md
Status: DRAFT / NOT VALIDATED
Project: YT6 Stability Engine
Organisation: YT6 Clarity Systems Ltd

Applicable Components:
- YT6 Benchmark Runner
- YT6 Evidence Reviewer
- YT6 Evidence Agent
- Contract Transformation Layer

Implementation Status: NOT AUTHORISED

---

## 1. Purpose

Establish a common interface contract for YT6's three
core agents while preserving their separate responsibilities.

The contract shall support:

- Deterministic processing
- Evidence integrity
- Traceability
- Explicit uncertainty
- Compatibility validation
- Safe automated handoffs
- Human oversight

Core Principle:

No agent may manufacture information to satisfy another
agent's requirements.

---

## 2. Agent Responsibilities

### 2.1 Benchmark Runner

The Runner SHALL:

1. Execute supplied benchmark instructions without
   altering prompts.
2. Preserve turn order.
3. Record actual model responses.
4. Record execution status.
5. Preserve Run and Task identifiers.
6. Generate a structured Run Record.

The Runner SHALL NOT:

- Score benchmark quality.
- Produce Reviewer conclusions.
- Invent missing responses.
- Modify historical execution evidence.

### 2.2 Evidence Reviewer

The Reviewer SHALL:

1. Consume recorded Runner output.
2. Evaluate execution integrity.
3. Evaluate response completeness where evidence permits.
4. Assess traceability.
5. Generate findings and review notes.
6. Record uncertainty and missing information.
7. Produce a structured Review Record.

The Reviewer SHALL NOT:

- Execute benchmark tasks.
- Modify Runner evidence.
- Invent numerical scores.
- Claim factual accuracy without sufficient evidence.
- Convert uncertainty into approval.

### 2.3 Evidence Agent

The Evidence Agent SHALL:

1. Validate submitted evidence inputs.
2. Verify required fields.
3. Verify traceability.
4. Preserve original Runner and Reviewer records.
5. Produce evidence, validation and audit statuses.
6. Generate evidence records only when requirements
   are satisfied.

The Evidence Agent SHALL NOT:

- Modify original Runner records.
- Modify original Reviewer records.
- Invent missing timestamps.
- Generate unsupported review scores.
- Rewrite Reviewer decisions.
- Treat DEFER as approval.
- Generate evidence when required validation fails.
- Claim successful integration without execution evidence.

Missing information must remain missing.

Preservation is not approval.

---

## 3. Contract Transformation Layer

### 3.1 Purpose

The Contract Transformation Layer operates between
the Evidence Reviewer and Evidence Agent.

Its purpose is to identify contract incompatibilities
before downstream evidence submission.

The layer is a validation and reporting component.

It is not authorised to modify source evidence
or generate Evidence Agent records.

### 3.2 Required Responsibilities

The Contract Transformation Layer SHALL:

1. Inspect submitted Reviewer artifacts.
2. Validate the applicable alignment schema.
3. Check Evidence Agent required-field presence.
4. Validate required-field values.
5. Evaluate evidence readiness independently.
6. Identify and report contract deficiencies.
7. Preserve source identifiers and traceability.
8. Report submission eligibility.
9. Block incompatible or unready submissions.
10. Preserve source-artifact integrity.

### 3.3 Prohibited Actions

The Contract Transformation Layer SHALL NOT:

- Modify original Runner artifacts.
- Modify original Reviewer artifacts.
- Invent missing timestamps.
- Generate unsupported numerical scores.
- Rewrite Reviewer decisions.
- Convert DEFER into approval.
- Silently rename incompatible fields.
- Fabricate missing evidence.
- Override Evidence Agent validation.
- Claim successful downstream processing
  without observed execution evidence.
  
### 3.4 Independent Validation Conditions

The Contract Transformation Layer SHALL report:

- alignment_schema_compatible
- evidence_fields_present
- evidence_values_valid
- evidence_fields_compatible
- evidence_ready

These conditions must remain distinguishable.

Proposed submission rule:

submission_allowed =
    alignment_schema_compatible
    AND evidence_fields_compatible
    AND evidence_ready

If any required condition is FALSE,
submission must be BLOCKED.

This rule describes proposed contract behaviour.

It does not establish successful positive-path
submission or actual Evidence Agent integration.

**Section Status: PROPOSED / NOT VALIDATED** 

### 3.5 Contract Compatibility Limitations

The existing Reviewer Evidence Alignment Schema
defines timestamp_utc but does not require it.

Evidence Agent V1 requires timestamp.

The alignment schema specifies:

additionalProperties: false

The schema does not define timestamp.

Therefore, a single unchanged JSON record cannot
satisfy both contracts under the current
direct-submission gate.

This finding is based on contract inspection.

It is not evidence of a successful positive-path test.

The Contract Transformation Layer SHALL NOT
silently rename timestamp_utc to timestamp.

Any mapping requires an explicit, versioned
architectural decision and validation.

**Finding Status: CONFIRMED BY CONTRACT INSPECTION**

**Positive-Path Submission: NOT DEMONSTRATED**
---

## 4. Versioned Runner Interface

### 4.1 Purpose

Define the proposed interface between the
YT6 Benchmark Runner and downstream components.

The interface must preserve execution evidence,
identifiers and traceability.

This section does not authorise changes to
the live Microsoft Foundry Runner.

### 4.2 Existing Canonical Runner Contract

The existing V1 schema is:

schemas/run_record.schema.json

It requires six fields:

- run_id
- task_id
- timestamp_utc
- runner_version
- execution_status
- runner_output

The existing schema specifies:

additionalProperties: false

### 4.3 Execution Status

Permitted V1 execution_status values:

- COMPLETE
- FAILED
- BLOCKED

The Runner must not introduce PARTIAL
without an approved schema revision.

Execution status must remain separate
from Reviewer decisions.

### 4.4 Evidence Preservation

The Runner SHALL:

1. Preserve original benchmark prompts.
2. Preserve execution order.
3. Record actual model responses.
4. Preserve Run and Task identifiers.
5. Record the actual execution timestamp.
6. Report missing execution information.
7. Preserve historical execution artifacts.

The Runner SHALL NOT:

- Generate Reviewer conclusions.
- Invent missing responses.
- Fabricate timestamps.
- Rewrite source evidence.
- Claim successful Evidence Agent integration.

### 4.5 Supplementary Execution Trace

The existing canonical V1 schema does not
permit additional undeclared fields.

A separate execution trace is proposed
for supplementary information such as:

- Turn number.
- Original prompt.
- Observed response.
- Execution notes.
- Feedback identifier.
- Applied benchmark configuration.
- Execution trace references.

The supplementary trace requires its own
approved and versioned schema.

### 4.6 Interface Validation

Before a Runner record is accepted
for downstream processing:

1. Validate the canonical JSON structure.
2. Verify required fields.
3. Verify permitted execution status.
4. Verify Run and Task identifiers.
5. Preserve source integrity.
6. Record validation deficiencies.

Schema validation does not establish
the factual accuracy of model-generated output.

### 4.7 Current Validation Evidence

TEST_021 demonstrated canonical Runner
schema validation within the tested scope.

Run ID:

RUN_EA85C265

Observed schema result:

PASS

Recorded Runner SHA-256:

D9BCB30A17A20DE0B7C85594F88D2B21F8F9E67EFFEC5F7A9A0BFE8B6AC5510E

This fingerprint identifies the previously
tested source artifact.

It does not establish universal Runner
correctness or downstream integration.

### 4.8 Outstanding Decisions

- Approve the V2 Runner interface.
- Define the supplementary execution-trace schema.
- Define batch Run ID allocation.
- Define stopping and retry conditions.
- Validate V2 regression behaviour.
- Authorise any future deployment.

### 4.9 Engineering Status

Runner V1 canonical validation:
PASS FOR TESTED RECORD

Runner V2 interface:
PROPOSED / NOT VALIDATED

Live Runner instruction changes:
NOT AUTHORISED

Actual Evidence Agent integration:
PENDING

**Section 4 Status: DRAFT / NOT VALIDATED**

---

## 5. Versioned Reviewer Interface

### 5.1 Purpose

Define the proposed interface between the
YT6 Evidence Reviewer and downstream components.

The Reviewer evaluates recorded execution evidence.

It must preserve uncertainty and distinguish
review decisions from execution status.

### 5.2 Reviewer Responsibilities

The Reviewer SHALL:

1. Consume verified Runner records.
2. Preserve Run and Task identifiers.
3. Evaluate execution evidence.
4. Record findings and review notes.
5. Identify missing or insufficient evidence.
6. Report review decisions separately
   from execution status.
7. Preserve source-artifact integrity.

The Reviewer SHALL NOT:

- Modify Runner evidence.
- Fabricate numerical scores.
- Invent missing timestamps.
- Convert uncertainty into approval.
- Claim unsupported factual accuracy.

### 5.3 Proposed V2 Review Decisions

The proposed decision values are:

- ACCEPT
- REJECT
- DEFER

ACCEPT:
Evidence satisfies approved review criteria.

REJECT:
Evidence fails approved review criteria.

DEFER:
Evidence is insufficient for a supported
acceptance or rejection decision.

These values remain PROPOSED.

They do not replace existing V1 enumerations
without an approved schema revision.

### 5.4 Engineering Status

Reviewer V2 Interface:
DRAFT / NOT VALIDATED

Decision Enumeration:
PROPOSED / NOT APPROVED

Live Reviewer Instructions:
UNCHANGED

**Section 5 Status: DRAFT / NOT VALIDATED**

### 5.5 Non-Computable Scoring

The Reviewer SHALL NOT generate a numerical score
when the available evidence is insufficient.

Proposed V2 representation:

{
  "review_score": null,
  "score_status": "NOT_COMPUTABLE"
}

When a score is supported by sufficient evidence,
the proposed representation is:

{
  "review_score": 91,
  "score_status": "COMPUTED"
}

The numerical value above is illustrative only.
It is not a new observed Reviewer result.

The scoring framework and computation rules
require separate approval and validation.

The existing V1 contracts must not be silently
replaced by this proposed representation.

**Scoring Contract Status: PROPOSED / NOT VALIDATED**

---

## 6. Versioned Evidence Agent Interface

### 6.1 Purpose

Define the proposed interface between the
Contract Transformation Layer and Evidence Agent.

The Evidence Agent is responsible for validating
authorised evidence submissions.

It must preserve original Runner and Reviewer
artifacts without modification.

This section does not authorise changes to
the live Microsoft Foundry Evidence Agent.

### 6.2 Existing V1 Input Requirements

Evidence Agent V1 requires:

- run_id
- task_id
- timestamp
- runner_output
- review_id
- review_status
- review_score
- review_decision

These requirements remain unchanged until
an approved versioned contract replaces them.

The Evidence Agent must reject submissions
that do not satisfy its applicable contract.

Missing information must not be fabricated.

### 6.3 Proposed V2 Validation Requirements

Before generating evidence, the Evidence Agent
SHALL verify:

1. Applicable submission contract version.
2. Required-field presence and value validity.
3. Alignment-schema compatibility.
4. Evidence readiness.
5. Source-artifact integrity.
6. Run and Task identifier consistency.
7. Reviewer decision eligibility.
8. Traceability to original source records.

Failure of any mandatory condition must prevent
approved evidence generation.

DEFER must not be treated as approval.

Missing or non-computable values must not be
replaced with fabricated information.

**Section 6.3 Status: PROPOSED / NOT VALIDATED**

### 6.4 Proposed Evidence Agent Output Contract

The Evidence Agent SHALL return structured
validation and evidence-processing results.

Existing V1 output fields include:

- run_id
- status
- traceability_status
- evidence_created
- validation_status
- audit_status

Permitted V1 status values:

- SUCCESS
- BLOCKED
- FAILURE

Traceability values:

- PASS
- WARNING
- FAIL

Validation values:

- VALID
- INVALID

Audit values:

- SUCCESS
- BLOCKED
- FAILURE

The proposed V2 interface must preserve
these distinctions.

A successful validation result must not
automatically imply successful evidence creation.

Evidence creation must be supported by
observed execution and traceability records.

No evidence record may be claimed to exist
without verification.

**Section 6.4 Status: PROPOSED / NOT VALIDATED**

### 6.5 Traceability and Source Integrity

The Evidence Agent SHALL verify the
following traceability relationships:

TASK → RUN → REVIEW → EVIDENCE → INDEX

Before evidence generation, the agent must:

1. Verify Task and Run identifiers.
2. Verify the source Runner record.
3. Verify the source Reviewer record.
4. Check source-artifact integrity.
5. Confirm submission authorisation.
6. Record missing or broken traceability links.

The Evidence Agent SHALL NOT:

- Modify original source artifacts.
- Invent missing traceability links.
- Treat DEFER as approval.
- Claim evidence creation without verification.

Incomplete traceability must be reported
rather than silently corrected.

**Section 6.5 Status: PROPOSED / NOT VALIDATED**

### 6.6 Proposed Traceability Validation Sequence

**Status: PROPOSED / NOT VALIDATED**

#### Purpose

Define the order in which traceability
relationships must be verified.

The system must not require evidence
or index records to exist before they
have been legitimately generated.

#### Stage 1: Pre-Submission Validation

Before Evidence Agent execution,
verify the available upstream chain:

TASK → RUN → REVIEW

Required checks:

1. Task identifier is present.
2. Run identifier is present.
3. Runner record exists.
4. Reviewer record exists.
5. Run and Task identifiers are consistent.
6. Source-artifact integrity is verified.
7. Reviewer decision eligibility is evaluated.
8. Required submission fields are validated.
9. Evidence readiness is evaluated.
10. Submission authorisation is confirmed.

Missing or incompatible information
must be reported without fabrication.

If a mandatory condition fails:

Submission Status: BLOCKED

Evidence Generation: NOT AUTHORISED

#### Stage 2: Evidence Agent Execution

Only an authorised and compatible
submission may proceed.

The Evidence Agent must:

1. Validate the received submission.
2. Preserve source-artifact references.
3. Record validation outcomes.
4. Generate evidence only when authorised
   requirements are satisfied.
5. Report execution failures accurately.

A successful submission-gate decision
does not establish successful Evidence
Agent execution.

#### Stage 3: Post-Generation Verification

After evidence generation, verify:

TASK → RUN → REVIEW → EVIDENCE

Required checks:

1. Evidence Record exists.
2. Evidence identifier is present.
3. Evidence references the correct Run.
4. Evidence references the correct Review.
5. Source integrity remains preserved.
6. Evidence generation status is verified.

Do not report successful evidence
generation without an observed record.

#### Stage 4: Evidence Index Verification

After successful evidence persistence,
verify the complete intended chain:

TASK → RUN → REVIEW → EVIDENCE → INDEX

Required checks:

1. Evidence Index entry exists.
2. Index references the correct Evidence Record.
3. Run and Task relationships remain consistent.
4. Review provenance remains traceable.
5. Required links can be independently verified.

The complete traceability chain may
be reported as PASS only when every
required relationship has been verified.

If any required link is missing or broken,
the system must report the deficiency.

A successful Evidence Agent execution
does not automatically establish
successful Evidence Index integration.

#### Stage 5: Final Traceability Assessment

The system SHALL distinguish:

- Pre-submission validation.
- Evidence Agent execution.
- Evidence Record verification.
- Evidence Index verification.
- Complete chain verification.

Each stage must have its own recorded result.

No stage may be reported as PASS solely
because an earlier stage succeeded.

### Engineering Status

Traceability sequencing:
PROPOSED / NOT VALIDATED

Complete end-to-end traceability:
NOT DEMONSTRATED

Actual Evidence Agent integration:
PENDING

**Section 6.6 Status: DRAFT / NOT VALIDATED**

### 6.7 Proposed Failure and DEFER Handling

**Status: PROPOSED / NOT VALIDATED**

#### Purpose

Define how the Evidence Agent should handle
failed validation, rejected submissions
and deferred Reviewer decisions.

Preservation is not approval.

#### Failure Handling

When mandatory validation fails,
the Evidence Agent SHALL:

1. Block approved evidence generation.
2. Record the observed validation deficiency.
3. Preserve original source references.
4. Preserve the original Reviewer decision.
5. Report the applicable failure status.
6. Avoid generating unsupported evidence.

Missing information must remain missing.

#### DEFER Handling

When the Reviewer decision is DEFER:

1. Preserve the original Review Record.
2. Record the unresolved evidence deficiency.
3. Prevent automatic approved evidence generation.
4. Preserve source identifiers and traceability.
5. Require a separately authorised resolution
   before reconsidering submission.

DEFER must never be silently converted
into ACCEPT or PASS.

#### Audit Preservation

A separate Audit Preservation Component
is proposed for retaining blocked,
rejected and deferred records.

This component remains:

DRAFT / NOT VALIDATED

Its implementation is not authorised.

#### Engineering Limitations

These requirements describe proposed V2 behaviour.

They do not establish actual Evidence Agent
execution or successful integration.

**Section 6.7 Status: PROPOSED / NOT VALIDATED**

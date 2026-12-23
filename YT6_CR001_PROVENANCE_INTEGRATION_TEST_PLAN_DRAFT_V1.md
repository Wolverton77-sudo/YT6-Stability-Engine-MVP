# YT6 CR-001
## Provenance Integration Test Plan Draft V1

Project: YT6 Stability Engine MVP
Organisation: YT6 Clarity Systems Ltd

Status: PROPOSED / NOT EXECUTED
Implementation: NOT AUTHORISED

CR-001: NOT APPROVED
CR-002: IN REVIEW
RUN_027: IN PROGRESS

## 1. PURPOSE

Test whether the experimental timestamp
provenance rule can be integrated with
a separately versioned V2 submission contract.

Preserve:

- Original source records.
- Original timestamps.
- Timestamp event meaning.
- Contract version identity.
- Independent mapping authorisation.
- Source-artifact integrity.
- Evidence traceability.

Existing V1 and V2 schemas
must remain unchanged.

No live Foundry changes are authorised.

## 2. TEST SUBJECTS

Existing experimental submission schema:

schemas/yt6_evidence_submission_v2_test.schema.json

Standalone timestamp provenance rule:

schemas/yt6_timestamp_provenance_rule_v1_test.schema.json

Proposed integration schema:

schemas/yt6_evidence_submission_provenance_integration_v1_test.schema.json

The integration schema must be
created as a separate versioned file.

Existing V1 schemas and the experimental
V2 submission schema must remain unchanged.

No integration implementation
is authorised by this test plan.

## 3. INTEGRATION TEST MATRIX

INT-001:
Valid DIRECT timestamp provenance.
Expected: ACCEPT.

INT-002:
MAPPED timestamp with valid mapping evidence.
Expected: ACCEPT.

INT-003:
MAPPED timestamp without mapping evidence.
Expected: REJECT.

INT-004:
UNKNOWN timestamp origin.
Expected: REJECT.

INT-005:
Missing timestamp origin.
Expected: REJECT.

INT-006:
Empty mapping object.
Expected: REJECT.

INT-007:
Mapping with invalid field types.
Expected: REJECT.

INT-008:
Unauthorised mapping.
Expected: BLOCK.

INT-009:
Incorrect timestamp event meaning.
Expected: BLOCK.

INT-010:
Source-integrity verification failure.
Expected: BLOCK.

INT-011:
Repeated identical inputs.
Expected: DETERMINISTIC.

INT-012:
Existing V2 contract regression.
Expected: NO UNAUTHORISED CHANGES.

All expected outcomes are proposed.
No integration tests have been executed.

## 4. INTEGRATION VALIDATION SEQUENCE

The proposed validation sequence is:

1. Identify the applicable contract version.
2. Validate submission structure.
3. Identify timestamp origin.
4. Validate timestamp provenance fields.
5. Check applicable mapping requirements.
6. Verify independent authorisation.
7. Verify source-artifact integrity.
8. Record the observed validation outcome.
9. Block or permit further processing
   according to approved policy.

Each validation stage must report
its result independently.

A structurally valid mapping record
does not establish authentic provenance.

A successful schema validation
does not establish Evidence Agent
integration or evidence creation.

No integration execution is authorised
by this draft test plan.

## 5. CONTRACT COMPATIBILITY

The existing experimental V2
submission schema uses:

additionalProperties: false

It does not define:

timestamp_origin

The standalone provenance rule
requires timestamp_origin.

Simply combining the two schemas
may reject otherwise valid records.

A separate versioned integration
schema must explicitly declare
the required provenance fields.

Existing schemas must remain unchanged.

No automatic contract mapping
or integration is authorised.

## 6. REQUIRED INTEGRATION TEST EVIDENCE

For every integration test, preserve:

1. Unique integration Test ID.
2. Applicable contract version.
3. Tested schema SHA-256 fingerprint.
4. Synthetic input artifact reference.
5. Input artifact SHA-256 fingerprint.
6. Expected validation outcome.
7. Actual observed validator output.
8. Validation errors, if any.
9. Source-integrity assessment.
10. Authorisation assessment.
11. Test decision: PASS, FAIL or INCONCLUSIVE.
12. Preserved execution evidence reference.

Expected outcomes must be defined
before test execution.

Synthetic inputs must be
explicitly identified.

A test must not be marked PASS
without supporting execution evidence.

Schema validation does not establish
Evidence Agent integration.

## 7. INTEGRATION ACCEPTANCE CONDITIONS

Integration may be considered validated
only when:

1. The versioned integration schema
   passes structural validation.
2. Positive-path tests pass.
3. Negative-path tests pass.
4. Timestamp provenance is enforced.
5. Independent authorisation is verified.
6. Source integrity is preserved.
7. Determinism is demonstrated.
8. Regression tests pass.
9. Execution evidence is preserved.
10. Required Evidence Agent integration
    is separately demonstrated.

Each condition must be assessed
independently.

A schema-level PASS does not establish
operational integration.

No integration acceptance is claimed.

## 8. ENGINEERING RESTRICTIONS

This test plan does not authorise:

1. Modifications to existing V1 schemas.
2. Changes to the experimental V2 schema.
3. Changes to historical evidence.
4. Live Microsoft Foundry agent changes.
5. Automatic timestamp mapping.
6. Automatic submission authorisation.
7. Unsupported evidence generation.

Any integration implementation requires
separate approval and controlled validation.

Original source records must remain
unchanged.

No proposed integration test
is claimed to have passed.

## 9. CURRENT ENGINEERING STATUS

Standalone provenance negative-path test:
PASS WITHIN TESTED SCOPE

Standalone provenance positive-path test:
PASS WITHIN TESTED SCOPE

Positive-path evidence preservation:
SHA-256 MATCH VERIFIED

Proposed integration schema:
NOT CREATED

Integration tests:
NOT EXECUTED

Full CR-001 acceptance:
PENDING

Evidence Agent integration:
NOT DEMONSTRATED

CR-001:
NOT APPROVED

CR-002:
IN REVIEW

RUN_027:
IN PROGRESS

Production authorisation:
NOT GRANTED

## 10. EXECUTION ORDER AND NEXT ACTION

Recommended first integration test:

INT-003
MAPPED timestamp without mapping evidence.

Expected result:
REJECT.

Before execution:

1. Create a separate versioned
   experimental integration schema.
2. Validate its JSON structure.
3. Record its SHA-256 fingerprint.
4. Prepare a synthetic test input.
5. Define the expected outcome.
6. Execute controlled validation.
7. Preserve actual execution evidence.

Do not modify existing V1 or V2 schemas.

Do not modify historical evidence.

Do not change live Foundry agents.

No integration test is claimed
to have passed.

CR-001: NOT APPROVED
CR-002: IN REVIEW
RUN_027: IN PROGRESS

Never lose the human in the engineering.

The evidence gets the last vote.

END OF DOCUMENT


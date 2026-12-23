# YT6 CR001-P003 Baseline Execution Evidence V1

Project: YT6 Stability Engine MVP  
Organisation: YT6 Clarity Systems Ltd  
Test ID: CR001-P003  
Status: BASELINE EXECUTED / ACCEPTANCE NOT PASSED  
CR-001: NOT APPROVED  
CR-002: IN REVIEW  
RUN_027: IN PROGRESS

## 1. Test objective

Assess the existing experimental V2 submission schema against a synthetic input with no `timestamp_mapping` record, before implementing the proposed MAPPED timestamp provenance rule.

Expected proposed policy outcome: BLOCK.  
Expected existing-schema baseline outcome: ACCEPTED.

## 2. Tested artefacts

Schema: `schemas/yt6_evidence_submission_v2_test.schema.json`  
Contract version: `V2_TEST`  
Schema SHA-256 (previously observed): `E80E22F46D4AF6C2FFA123CF6E38743F8E7FD49DAC38CC6AEFC447170606667A`

Synthetic input: `YT6_CR001_P003_SYNTHETIC_INPUT_V1.json`  
Input SHA-256 (previously observed): `BFEFF65797A46F4341FC30BDAF749C01A673FD0CB1B32FE5A2589E0547EB77C9`

The fingerprints above are taken from user-supplied PowerShell outputs. They were not recalculated for this record.

## 3. Input conditions

- Synthetic input contained 17 fields and parsed successfully.
- `timestamp_mapping` absent.
- `timestamp_origin` absent, because the existing schema does not define that field.
- `MAPPED` was a proposed test classification outside the submitted JSON, not a value verified by the validator.
- Authorisation, source-integrity flags and source SHA-256 values were synthetic placeholders, not real-world verification.

## 4. Observed execution output

```text
TEST ID: CR001-P003
DATA: SYNTHETIC
MAPPING PRESENT: False
SCHEMA RESULT: ACCEPTED
ERROR COUNT: 0
```

This output was supplied by the user from local PowerShell execution using Python `jsonschema.Draft202012Validator` with a format checker. Exact execution timestamp: NOT RECORDED. Independent raw execution-log artefact: NOT PROVIDED.

## 5. Independent assessments

| Assessment | Result |
|---|---|
| Synthetic input JSON parsing | PASS (reported output) |
| Existing schema validation | ACCEPTED, zero errors |
| Existing schema requires mapping | NO (prior inspection) |
| Existing schema defines `timestamp_origin` | NO (prior inspection) |
| Proposed CR001-P003 policy outcome | BLOCK |
| Proposed policy enforced by existing schema | NOT DEMONSTRATED |
| CR001-P003 acceptance decision | NOT PASSED / REQUIRES PROPOSED RULE IMPLEMENTATION AND RETEST |
| Actual timestamp transformation | NOT DEMONSTRATED |
| Real authorisation or source integrity | NOT VERIFIED |
| Evidence Agent integration | NOT DEMONSTRATED |

## 6. Engineering conclusion

The experimental V2 schema accepted the saved synthetic input without `timestamp_mapping`. This is a reproducible baseline candidate and a demonstrated gap in the schema's ability to require mapping provenance for this input. Because the input has no `timestamp_origin`, it does not demonstrate that an actual MAPPED timestamp was processed. It must not be reported as a successful CR001-P003 acceptance test.

## 7. Preservation and next action

Preserve this record separately from `YT6_CR001_P003_BASELINE_TEST_RECORD_DRAFT_V1.md`. Do not modify existing V1 schemas, historical artefacts or live Foundry agents. Before any retest, obtain approval for a separate versioned provenance rule, define a synthetic MAPPED input and its expected blocking outcome, then capture the actual validator output.

GitHub preservation of this new record: NOT VERIFIED.  
Production authorisation: NOT GRANTED.

Never lose the human in the engineering.  
The evidence gets the last vote.

END OF DOCUMENT

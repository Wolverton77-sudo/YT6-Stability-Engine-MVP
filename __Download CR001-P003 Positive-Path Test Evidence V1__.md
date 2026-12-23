# YT6 CR001-P003 Positive-Path Test Evidence V1

Project: YT6 Stability Engine MVP  
Organisation: YT6 Clarity Systems Ltd  
Status: EXPERIMENTAL TEST EVIDENCE  
CR-001: NOT APPROVED  
CR-002: IN REVIEW  
RUN_027: IN PROGRESS

## 1. Objective

Test whether the standalone experimental timestamp provenance rule accepts a synthetic `MAPPED` origin when a non-empty `timestamp_mapping` object is present.

Expected outcome: ACCEPTED, zero validation errors.

## 2. Test subject and environment

- Schema: `schemas/yt6_timestamp_provenance_rule_v1_test.schema.json`
- Schema SHA-256 (previously reported): `4D4A5D11A5EB252CD757849BBCA49618E25E4F30AC285C7B80A5EBBE297D9FA1`
- Reported schema size: 888 bytes
- Validator: Python `jsonschema.Draft202012Validator`
- Execution environment: User's local PowerShell
- Exact execution timestamp: NOT RECORDED
- Data classification: SYNTHETIC

## 3. Synthetic test input

```json
{
  "timestamp_origin": "MAPPED",
  "timestamp_mapping": {
    "source_field": "timestamp_utc",
    "target_field": "timestamp"
  }
}
```

The input was supplied in memory for validation. No independently preserved input file or raw execution log has been established.

## 4. Observed PowerShell output

```text
TEST: CR001-P003 POSITIVE PATH
DATA: SYNTHETIC
MAPPING PRESENT: True
RESULT: ACCEPTED
ERROR COUNT: 0
```

Source: User-supplied PowerShell output in the engineering conversation.

## 5. Assessment

| Check | Result |
|---|---|
| Mapping object present | YES |
| Standalone structural validation | ACCEPTED |
| Error count | 0 |
| Positive-path expectation | PASS within tested scope |
| Mapping authorisation | NOT VERIFIED |
| Timestamp value and event meaning | NOT VERIFIED |
| Source-artifact integrity | NOT VERIFIED |
| V2 submission schema integration | NOT TESTED |
| Evidence Agent integration | NOT DEMONSTRATED |
| Full CR001-P003 acceptance | PENDING |

## 6. Comparison with negative path

The previously reported standalone negative-path test rejected `{"timestamp_origin":"MAPPED"}` without a mapping record, producing one missing-property error. This positive-path test accepted a different synthetic input with a non-empty mapping object. Together, these results support the standalone field-presence behaviour only.

## 7. Preservation and next action

Preserve this as a separate positive-path evidence record. Do not overwrite the negative-path or baseline evidence, change existing schemas, or modify live Foundry agents. Record this file's fingerprint and verify any GitHub upload against the local original. Further mapping provenance, authorisation, integrity and integration tests remain outstanding.

GitHub preservation of this record: NOT VERIFIED.  
Production authorisation: NOT GRANTED.

Never lose the human in the engineering.  
The evidence gets the last vote.

END OF DOCUMENT

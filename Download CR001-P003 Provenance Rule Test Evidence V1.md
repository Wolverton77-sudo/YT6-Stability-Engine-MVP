# YT6 CR001-P003 Provenance Rule Test Evidence V1

Project: YT6 Stability Engine MVP  
Organisation: YT6 Clarity Systems Ltd

Status: EXPERIMENTAL TEST EVIDENCE  
CR-001: NOT APPROVED  
CR-002: IN REVIEW  
RUN\_027: IN PROGRESS

## 1\. Test Objective

Verify that the standalone experimental timestamp-provenance rule rejects a synthetic record with `timestamp\_origin` set to `MAPPED` when `timestamp\_mapping` is absent.

Expected result: REJECTED.

## 2\. Test Subject

Schema: `schemas/yt6\_timestamp\_provenance\_rule\_v1\_test.schema.json`  
Schema version: Experimental V1 rule  
 Schema SHA-256: 4D4A5D11A5EB252CD757849BBCA49618E25E4F30AC285C7B80A5EBBE297D9FA1
Execution timestamp: NOT RECORDED  
Environment: Local PowerShell / Python `jsonschema.Draft202012Validator`

## 3\. Synthetic Input

```json
{
  "timestamp\_origin": "MAPPED"
}
```

Mapping present: False.  
Data classification: SYNTHETIC.  
Input artifact: In-memory test object; separate input file NOT PRESERVED.

## 4\. Observed PowerShell Output

```text
TEST: CR001-P003
DATA: SYNTHETIC
MAPPING PRESENT: False
RESULT: REJECTED
ERROR COUNT: 1
ERROR: 'timestamp\_mapping' is a required property
```

Source of result: User-supplied PowerShell output in the engineering conversation. An independently saved raw execution log was not supplied.

## 5\. Assessment

* JSON parsing: PASS, as previously reported.
* JSON Schema structure: PASS, as previously reported; two rules.
* Standalone missing-mapping negative path: PASS within tested scope.
* Existing V2 submission schema integration: NOT TESTED.
* Mapping provenance authenticity: NOT VERIFIED.
* Independent mapping authorisation: NOT VERIFIED.
* Historical source integrity: NOT ASSESSED by this synthetic test.
* Evidence Agent integration: NOT DEMONSTRATED.
* Full CR001-P003 acceptance: PENDING.

## 6\. Baseline Comparison

Existing experimental V2 submission schema baseline: ACCEPTED a different synthetic submission without `timestamp\_mapping` (zero errors). That input did not contain `timestamp\_origin`.

Standalone provenance rule: REJECTED the synthetic `MAPPED` origin without a mapping record (one error).

These are distinct test subjects and inputs. The standalone PASS must not be presented as an integrated contract PASS.

## 7\. Preservation and Next Action

Preserve this record separately from `YT6\_CR001\_P003\_BASELINE\_TEST\_RECORD\_DRAFT\_V1.md` and the baseline execution evidence. Record the tested provenance schema's SHA-256, preserve the exact input and raw execution output, and conduct controlled additional tests before any integration proposal.

GitHub preservation of this record: NOT VERIFIED.  
Production authorisation: NOT GRANTED.

Never lose the human in the engineering.  
The evidence gets the last vote.

END OF DOCUMENT


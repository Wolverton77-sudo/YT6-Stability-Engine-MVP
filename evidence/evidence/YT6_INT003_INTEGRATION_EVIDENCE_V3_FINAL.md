

# YT6 INT-003 INTEGRATION EVIDENCE V3





Project: YT6 Stability Engine MVP

Organisation: YT6 Clarity Systems Ltd

Engineering principle: YT6 Evidence-First Engineering



Document status: EXPERIMENTAL EVIDENCE

Production authorisation: NOT GRANTED



## 1. DOCUMENT CONTROL



Evidence ID: YT6-INT003-EV-V3
Test ID: INT-003
Version: 3



Supersedes: V2 for reporting purposes only



Original V1 report:

YT6_INT003_INTEGRATION_EVIDENCE_V1.md



Original V1 SHA-256:

C5FA8C0C7AD9F67BE17CA333B272D4F228B973CCCB70A440B801E8FF6BC4D715



Original V1 status:

INCOMPLETE / PRESERVED UNCHANGED



## 2. TEST OBJECTIVE



Verify that the experimental provenance integration

schema rejects a synthetic submission when:



timestamp_origin = MAPPED



and:



timestamp_mapping is absent.



Expected outcome:

REJECT



## 3. INTEGRATION SCHEMA



Filename:

yt6_evidence_submission_provenance_integration_v1_test.schema.json



GitHub commit:

de5b48d



Recorded SHA-256:

AFFE517B688F8D40F0B1F4613A6501B4D87E9B38D77BCACC500FE0A25429D3D4



JSON parsing:

PASS



JSON Schema structural validation:

PASS



GitHub-to-local downloaded-copy comparison:

PASS



## 4. SYNTHETIC TEST INPUT



Filename:

YT6_INT003_SYNTHETIC_INPUT_V1.json



Recorded SHA-256:

AFD4899C01D2E1328580A94546B7D7FA45B31E5126DA64ECAF51C3F5855C9438



Data classification:

SYNTHETIC



timestamp_origin:

MAPPED



timestamp_mapping:

ABSENT



submission_authorised:

false



evidence_ready:

false



source_integrity_verified:

false



Synthetic source fingerprints were used.



No genuine Evidence Agent submission occurred.



## 5. OBSERVED EXECUTION



Execution environment:

Windows PowerShell / Local Python



Observed output:



TEST: INT-003

DATA: SYNTHETIC

RESULT: REJECTED

ERROR COUNT: 1

ERROR: 'timestamp_mapping' is a required property



## 6. ENGINEERING ASSESSMENT



Expected:

REJECT



Observed:

REJECTED



Error count:

1



Error message:

'timestamp_mapping' is a required property



Assessment:

PASS WITHIN TESTED SCOPE



The experimental integration schema rejected the

synthetic MAPPED submission because the required

timestamp_mapping field was absent.



No unexpected validation errors were reported.



## 7. LIMITATIONS



This test does not demonstrate:



\- Authentic timestamp provenance.

\- Mapping authorisation.

\- Timestamp event meaning.

\- Genuine source-integrity verification.

\- Successful positive-path integration.

\- Evidence Agent execution.

\- Full end-to-end pipeline operation.

\- Production readiness.



## 8. PRESERVATION

Historical source schemas:
UNCHANGED

Historical Runner and Reviewer evidence:
UNCHANGED

Original V1 evidence report:
PRESERVED / INCOMPLETE

Original V1 SHA-256:
C5FA8C0C7AD9F67BE17CA333B272D4F228B973CCCB70A440B801E8FF6BC4D715

Original V2 evidence report:
PRESERVED / MARKDOWN FORMATTING ISSUE

Original V2 SHA-256:
AAD6F9EB056A009DB5B2E3B464B04BEEEC4F0B407A3761C6682293620FD9BA16

V3 final evidence report:
LOCAL VERIFICATION PENDING

GitHub evidence preservation:
PENDING

## 9. ENGINEERING STATUS



INT-003:

PASS WITHIN TESTED SCOPE



CR-001:

NOT APPROVED



CR-002:

IN REVIEW



RUN_027:

IN PROGRESS



Evidence Agent integration:

NOT DEMONSTRATED



Production authorisation:

NOT GRANTED



## 10. NEXT CONTROLLED ACTION

Verify the complete Version 3 evidence report.

Calculate its SHA-256 fingerprint.

Preserve the verified report and synthetic input
in GitHub without overwriting historical evidence.

Do not begin another integration test until
INT-003 evidence preservation is complete.

Never lose the human in the engineering.
The evidence gets the last vote.

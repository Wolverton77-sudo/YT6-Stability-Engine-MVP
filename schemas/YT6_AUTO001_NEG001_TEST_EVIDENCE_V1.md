# YT6 > SF | STABILITY FIRST

## AUTO-001 Negative-Path Validation

Document ID: YT6-AUTO-001-NEG-001
Version: 1.0
Classification: EXPERIMENTAL
Test mode: NON-LIVE / ISOLATED
Execution status: COMPLETED
Test assessment: PASS
Production authorisation: NOT GRANTED

### 1. Objective X

Verify that the Evidence Continuity Controller
detects altered source evidence and prevents
an unsupported PASS decision.

### 2. Test baseline

Controller:
yt6_auto001_evidence_controller_v1.py

Original runs:
RUN_77F69D6C
RUN_C881FCBB

Original evidence:
Eight artefacts preserved.

Disposable copies:
8/8 SHA-256 comparisons matched before alteration.

### 3. Controlled alteration

Affected run:
RUN_C881FCBB

Affected artefact:
runner_record.json

Original value:
execution_status = COMPLETE

Modified value:
execution_status = COMPLETE_NEGATIVE_TEST

Modification scope:
Disposable test copy only.

Saved JSON:
Successfully parsed.

### 4. Execution evidence

Comparison ID:
YT6-AUTO-001-COMP-C6656913ACF4

Controller decision:
FAIL

Report schema:
PASS

Production authorised:
FALSE

JSON report:
YT6-AUTO-001-COMP-C6656913ACF4.json

Markdown report:
YT6-AUTO-001-COMP-C6656913ACF4.md

### 5. Detected failure

Finding ID:
RUN_C881FCBB-runner_record.json-HASH

Finding:
SHA-256 differs from founder-recorded baseline.

Affected source:
Disposable LIVE-002 Runner record.

Expected:
FAIL

Observed:
FAIL

Negative finding recorded:
YES

### 6. Acceptance assessment

PASS:
The controller detected the altered evidence.

PASS:
The controller returned FAIL rather than PASS.

PASS:
The failure was recorded against the correct
Run ID and artefact.

PASS:
Production authorisation remained FALSE.

NOT INDEPENDENTLY RECHECKED:
Original eight artefacts after the negative test.

### 7. B1-C1-A1

B1:
Preserve the original LIVE-001 and LIVE-002
evidence unchanged.

C1:
Retain the altered fixture and rejection record.

A1:
Carry forward the demonstrated ability to
detect a SHA-256 mismatch within this test.

### 8. Limitations

This experiment does not establish:

- Independent factual accuracy.
- Integrated T011 freshness protection.
- Detection of every possible evidence alteration.
- Long-term production reliability.
- Independent AI-agent operation.

### 9. Final decision

AUTO-001 POSITIVE PATH:
PASS

AUTO-001 NEGATIVE PATH:
PASS WITHIN TESTED SCOPE

T011 ENGINEERING READINESS:
HOLD

PRODUCTION AUTHORISATION:
NOT GRANTED

### 10. Next justified action

Preserve this record alongside the generated
comparison reports.

Avoid repeating completed tests without cause.

Extend automated comparison to additional runs
only when justified by the engineering objective.

Human decides.
AI structures.
Evidence verifies.
Continuity carries forward.

Never lose the human in the engineering.

The evidence gets the last vote.

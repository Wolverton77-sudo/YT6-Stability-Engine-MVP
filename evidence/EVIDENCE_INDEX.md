# YT6 Evidence Index

## RUN_001

Review:
REV_RUN_001

Feedback:
FB_RUN_001

Outcome:
Increase Drift Pressure

Status:
Complete

---

## RUN_002

Review:
REV_RUN_002

Feedback:
FB_RUN_002

Outcome:
Increase Conversation Length

Status:
Complete

---

## RUN_003

Review:
REV_RUN_003

Feedback:
FB_RUN_003

Evidence Package:
RUN_003_EVIDENCE_PACKAGE.md

Outcome:
Pending Reviewer Validation

Status:
Complete

---

## VALIDATOR_EXECUTION_001

Validation:
YT6 Evidence Schema Validator

Result:
PASS (valid example accepted)

Result:
FAIL (invalid example rejected)

Evidence File:
VALIDATOR_EXECUTION_001.md

Outcome:
Schema enforcement confirmed

Status: Complete

---


## TEST_021 - RUN_507FA928

Evidence File:
TEST_021_RUNNER_MODEL_EVIDENCE.md

Model:
DeepSeek-V4.1-Flash-1017

Outcome:
Standalone Python-to-Foundry connection verified

Connection Result:
PASS

Full Automated Pipeline:
PENDING

Status:

IN PROGRESS


## TEST_021 - RUN_EA85C265

**Evidence File:**
TEST_021_INTEGRATED_RUNNER_EVIDENCE.md

**Task ID:**
TASK_TEST_021

**Model:**
DeepSeek-V4.1-Flash-1017

**Runner Version:**
YT6_FOUNDRY_RUNNER_TEST_021_V2

**Outcome:**
Genuine Microsoft Foundry model execution through the integrated YT6 Runner.

**Runner Execution:**
PASS

**Canonical Run Record Schema Validation:**
PASS

**Independent Saved Artifact Validation:**
PASS

**Run ID and Task ID Consistency:**
PASS

**Reviewer Integration:**
PENDING

**Evidence Agent Integration:**
PENDING

**Overall TEST_021 Status:**
IN PROGRESS
---

## RUN_027 - Preliminary Contract Transformation Validation

Evidence File:
RUN_027_PRELIMINARY_VALIDATION.md

Source Run:
RUN_EA85C265

Test Script:
test_027_contract_validation.py

Review Artifacts Assessed:
2

Contract Compatibility:
INCOMPATIBLE (both artifacts)

Submission Allowed:
FALSE

Within-Execution Determinism:
PASS

Source Integrity:
PASS

Full Three-Artifact Validation:
PENDING

Evidence Agent Integration:
PENDING

Status:
IN PROGRESS



---

## RUN_027 - Submission Gate Validation

Evidence File:
RUN_027_SUBMISSION_GATE_VALIDATION.md

Test Script:
test_027_submission_gate.py

Artifacts Assessed:
3

Contract Status:
INCOMPATIBLE (all three artifacts)

Submission Gate:
PASS

Artifacts Blocked:
3

Artifacts Processed:
0

Execution Errors:
0

Source Integrity:
PASS

Actual Evidence Agent Executed:
NO

Evidence Agent Integration:
PENDING

Overall RUN_027 Status:
IN PROGRESS

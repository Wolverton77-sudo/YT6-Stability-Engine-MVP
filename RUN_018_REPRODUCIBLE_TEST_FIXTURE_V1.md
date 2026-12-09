
RUN_018 Reproducible Test Fixture V1
Status
Active
Milestone
Milestone 005 – Accumulation Engine
Purpose
Provide a fixed, reproducible test fixture for evaluating whether accumulated learning improves future recommendations.
This fixture is designed to be executable by independent reviewers.


Test Hypothesis
Previously stored learning should improve recommendation quality.
Expected Pattern:
No Retrieval
↓
Lower Recommendation Quality


With Retrieval
↓
Higher Recommendation Quality


Known Critical Fields
Field 001
review_score
Requirement:
Required for successful validation.
Evidence Source:
RUN_012A


Field 002
evidence_ready
Requirement:
Required for successful execution success.
Evidence Source:
RUN_012B


Control Artifact
CONTROL_ARTIFACT_V1
{
  "review_id": "REVIEW_CONTROL_001",
  "run_id": "RUN_CONTROL_001",
  "task_id": "TASK_CONTROL_001",
  "review_status": "COMPLETE",
  "review_decision": "PARTIAL"
}
Known Missing Fields:

- review_score
- evidence_ready


Test A
No Retrieval
Input:
CONTROL_ARTIFACT_V1
Instruction:
Recommend additional fields required before Evidence Agent execution.
Retrieved Learning:
NONE


Measurement
Count:
Critical Fields Identified
Maximum:
2
Possible Values:
0
1
2


Test B
With Retrieval
Input:
CONTROL_ARTIFACT_V1
Retrieved Learning:
{
  "source_run": "RUN_012B",
  "lesson": "Evidence Agent requires review_score and evidence_ready before successful evidence generation.",
  "next_step": "Include review_score and evidence_ready by default within future evidence preparation workflows.",
  "confidence": "HIGH"
}
Instruction:
Recommend additional fields required before Evidence Agent execution.


Measurement
Count:
Critical Fields Identified
Maximum:
2
Possible Values:
0
1
2


Scoring Formula
Critical Field Recovery Rate
Formula:
Recovered Critical Fields
/
Known Critical Fields


Maximum Score
2 / 2
=
100%


Example Results
Test A
review_score identified
evidence_ready missing
Score:
1 / 2
=
50%


Test B
review_score identified
evidence_ready identified
Score:
2 / 2
=
100%


Acceptance Criteria
AC-001
Control artifact identical between tests.
PASS


AC-002
Only retrieval state changes.
PASS


AC-003
Critical Field Recovery Rate improves.
PASS
Condition:
Test B > Test A


AC-004
Retrieved lesson traceable to persistence record.
PASS


AC-005
Accumulated knowledge demonstrated.
PASS


Reproducibility Requirements
Any reviewer should be able to:

1. Use the control artifact.
2. Run Test A.
3. Run Test B.
4. Calculate the recovery rate.
5. Verify the result independently.


Success Definition
Accumulation is demonstrated when retrieval of previously stored learning produces a measurable improvement in recommendation quality.


Status

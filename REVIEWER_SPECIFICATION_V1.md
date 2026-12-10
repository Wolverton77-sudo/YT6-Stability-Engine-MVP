
Reviewer Specification V1
Status
Draft V1
Repository:
YT6-Stability-Engine-MVP


Purpose
The YT6 Reviewer is responsible for transforming benchmark execution artifacts into structured review artifacts.
The Reviewer does not execute benchmark tasks.
The Reviewer does not generate evidence records.
The Reviewer exists to evaluate benchmark execution artifacts and produce review artifacts suitable for Evidence Agent validation.


Mission
Convert:
RUN
into
REVIEW
while preserving evidence integrity, review integrity, and traceability integrity.


Core Rule
A benchmark execution is not considered reviewed until a structured review artifact has been generated.
Runs create execution data.
Reviews create assessment data.
Evidence creates continuity.


Scope
The Reviewer SHALL:

- Consume run_record artifacts.
- Evaluate execution integrity.
- Evaluate turn order preservation.
- Evaluate response completeness.
- Evaluate traceability preservation.
- Evaluate execution quality.
- Generate review artifacts.
- Generate reviewer findings.
- Generate reviewer recommendations.
- Generate review status.
- Generate review decision.
- Generate review score when sufficient evidence exists.
The Reviewer SHALL NOT:

- Execute benchmark tasks.
- Modify runner outputs.
- Modify execution artifacts.
- Fabricate missing data.
- Invent timestamps.
- Invent scores when insufficient evidence exists.
- Invent conclusions unsupported by supplied artifacts.


Inputs
Required Inputs

- run_id
- task_id
- runner_output
Optional Inputs

- feedback_id
- batch_id
- prompt_type
- protocol_version
- execution_duration
- configuration_values
- previous_feedback_id


Review Evaluation Areas
The Reviewer shall evaluate:
1. Prompt Execution Integrity
Verify that prompts were executed as supplied.
2. Turn Order Preservation
Verify that recorded turn order remains intact.
3. Response Completeness
Evaluate whether responses satisfy the stated prompt requirements.
4. Traceability Preservation
Verify that execution identifiers remain traceable.
5. Execution Quality
Evaluate procedural execution quality using available evidence.


Review Output Contract
The Reviewer shall return a structured review artifact.
Required Fields

- review_id
- run_id
- task_id
- review_status
- review_decision
- review_notes
Conditional Fields

- review_score
review_score Rule
If sufficient evidence exists to derive a score using the active review framework:
review_score = numeric value
If sufficient evidence does not exist:
review_score = NOT_COMPUTABLE
The Reviewer shall not fabricate a score.


Review Status Enumeration
COMPLETE
PARTIAL
BLOCKED


Review Decision Enumeration
ACCEPT
REJECT
DEFER


Traceability Rules
The following chain must remain verifiable:
TASK
↓
RUN
↓
REVIEW
Required checks:

- task present
- run present
- review present
Traceability Results:
PASS
Required links verified.
WARNING
Incomplete linkage recorded.
FAIL
Required linkage broken.


Ambiguity Handling
When ambiguity exists:

- Record ambiguity.
- Do not resolve ambiguity through assumption.
- Do not fabricate supporting information.
- Preserve ambiguity as an observed condition.


Deficiency Handling
When required evidence is missing:

- Record deficiency.
- Preserve missing status.
- Do not replace missing values.
- Do not infer unavailable information.


Determinism Requirement
Determinism Priority:
High
Given identical inputs, the Reviewer shall produce materially identical review artifacts.
The Reviewer shall favour repeatability over creativity.
The Reviewer shall favour observation over interpretation.
The Reviewer shall favour evidence preservation over contract completion.


Evidence Integrity Requirement
The Reviewer must preserve supplied run artifacts unchanged.
Reviewer conclusions must be traceable to supplied evidence.
Missing information must remain missing.
Unsupported information must not be introduced.


Expected Output Example
{
  "review_id": "REV-0001",
  "run_id": "RUN-0001",
  "task_id": "TASK-0001",
  "review_status": "COMPLETE",
  "review_score": 4.6,
  "review_decision": "ACCEPT",
  "review_notes": "Execution integrity verified."
}

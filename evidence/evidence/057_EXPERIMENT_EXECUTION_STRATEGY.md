
EXPERIMENT EXECUTION STRATEGY
Status: Active
Version: MVP v0.2
Last Updated: 2026-12-07


Purpose
Define the execution methodology for MVP v0.2 automation experiments.
The purpose of this document is to ensure all automation experiments are performed consistently, evaluated using the same criteria, and recorded using evidence-based conclusions.


Scope
This strategy applies to:
EXP_001 Automation Infrastructure Investigation
EXP_002 Browser Automation Experiment
EXP_003 Computer Use Experiment
Future experiments should follow the same methodology unless explicitly superseded.


Core Principle
Experiments exist to gather evidence.
Experiments are not intended to confirm assumptions.
A successful experiment may result in:

- PASS
- PARTIAL
- FAIL
All outcomes are valid if supported by evidence.


Experiment Lifecycle
Stage 1
Preparation
Objective:
Establish experiment purpose and success criteria.
Required Artifacts:

- Experiment Definition
- Investigation Notes
- Supporting Discovery Documents
Status:
Complete for EXP_001–EXP_003


Stage 2
Execution
Objective:
Interact directly with the capability under test.
Evidence Types:

- Screenshots
- Configuration screens
- Observed behaviours
- Setup requirements
- Capability descriptions
All observations must be recorded as observed.
Assumptions are prohibited.


Stage 3
Validation
Objective:
Compare observations against experiment objectives.
Questions:

- Did the capability function?
- Did the capability reduce workflow effort?
- Did the capability introduce new complexity?
- Did the capability preserve traceability?


Stage 4
Result Classification
Objective:
Assign final experiment outcome.
Allowed Results:
PASS
PARTIAL
FAIL


PASS Criteria
PASS may be assigned when:

- Capability operates successfully.
- Capability demonstrates workflow relevance.
- Capability reduces one or more manual workflow steps.
- Evidence supports the conclusion.


PARTIAL Criteria
PARTIAL may be assigned when:

- Capability operates successfully.
- Workflow relevance exists.
- Significant limitations remain.
- Further testing is required.


FAIL Criteria
FAIL may be assigned when:

- Capability cannot be configured.
- Capability cannot perform required tasks.
- Capability provides no meaningful workflow value.
Failure remains a useful outcome.


Evidence Standards
Evidence shall be:

- Directly observed
- Reproducible where possible
- Recorded without interpretation
Evidence shall not be:

- Assumed
- Estimated
- Inferred without observation


Scoring Framework
Each experiment should be assessed against:
Workflow Impact
Scale:
Low Medium High


Complexity
Scale:
Low Medium High


Traceability Preservation
Scale:
Low Risk Moderate Risk High Risk


Automation Potential
Scale:
Low Medium High


Comparative Evaluation
Experiments should be compared using identical criteria.
Current Comparison Set:
Candidate A
Foundry MCP


Candidate B
Browser Automation


Candidate C
Computer Use


Decision Framework
Implementation decisions should be made only after:

1. Experiment completion
2. Evidence review
3. Comparative analysis
No automation path should be selected solely on marketing descriptions or assumptions.


Repository Output Requirements
Each completed experiment should produce:
Experiment Record
Observed Results
PASS / PARTIAL / FAIL Result
Recommended Next Action
Supporting Evidence References


Success Definition
MVP v0.2 experimentation is considered successful when sufficient evidence exists to select the most practical automation path for reducing manual Runner → Reviewer workflow actions.
The objective is evidence-driven implementation selection rather than premature implementation.


Expected Outcome
This strategy provides a consistent framework for evaluating automation candidates and ensures future implementation decisions are supported by observed evidence rather than speculation.
End Strategy.

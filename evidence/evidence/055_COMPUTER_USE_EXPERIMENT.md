
COMPUTER USE EXPERIMENT
Status: Planned
Experiment ID: EXP_003
Version: MVP v0.2
Last Updated: 2026-12-07


Purpose
Execute the first practical investigation of the Computer Use capability within Azure AI Foundry.
The objective is to determine whether Computer Use can reduce manual workflow activity within the YT6 Stability Engine benchmark-review process.
This experiment focuses on observable behaviour rather than assumed capability.


Background
Previous investigations identified Computer Use as one of the highest-priority automation candidates available within the Foundry Tool Catalog.
Reference Documents:

- 041_MANUAL_WORKFLOW_MAP.md
- 042_AUTOMATION_CANDIDATE_ANALYSIS.md
- 050_AUTOMATION_EXPERIMENT_001.md
- 051_TOOL_CATALOG_ANALYSIS.md
- 053_COMPUTER_USE_INVESTIGATION.md


Experiment Objective
Determine whether Computer Use is capable of performing workflow actions relevant to:
Runner ↓ Reviewer
automation.


Experiment Question
Primary Question:
Can Computer Use reduce one or more manual workflow steps currently performed by the operator?


Current Workflow
Runner ↓ Anthony ↓ Reviewer
Status:
Operational


Candidate Workflow
Runner ↓ Computer Use ↓ Reviewer
Status:
Experimental


Investigation Areas
Area 1
Configuration Requirements
Questions:

- Does Computer Use require authentication?
- Does Computer Use require setup?
- Does Computer Use require permissions?
Status:
Not Tested


Area 2
Execution Capabilities
Questions:

- Can Computer Use interact with applications?
- Can Computer Use perform multi-step actions?
- Can Computer Use execute structured workflows?
Status:
Not Tested


Area 3
Workflow Applicability
Questions:

- Can Computer Use move information between workflow stages?
- Can Computer Use reduce operator actions?
- Can Computer Use support benchmark lifecycle operations?
Status:
Not Tested


Comparison Target
Reference Experiment:
EXP_002
Document:
054_BROWSER_AUTOMATION_EXPERIMENT.md
Purpose:
Enable direct comparison between:
Browser Automation
and
Computer Use
using equivalent evaluation criteria.


Evidence Requirements
The experiment shall record:

- Configuration evidence
- Setup requirements
- Capability descriptions
- Supported workflow actions
- Observed limitations
Only directly observed behaviour may be recorded.


Success Conditions
The experiment is considered successful if one or more of the following are demonstrated:

- Workflow execution capability
- Application interaction capability
- Repetitive task automation
- Reduction of manual workflow actions


Partial Success Conditions
The experiment is considered partially successful if:

- Computer Use can be configured successfully.
- Relevant workflow capabilities are observed.
- Automation potential is demonstrated.
Even if full Runner → Reviewer automation is not achieved.


Failure Conditions
The experiment is considered unsuccessful if:

- Computer Use cannot be configured.
- Computer Use cannot perform workflow actions.
- No reduction in manual workflow effort is possible.
Failure remains a valid experimental outcome.


Risks
Risk:
Assumed functionality exceeds actual capability.
Mitigation:
Record only observed evidence.


Risk:
Workflow applicability is overestimated.
Mitigation:
Validate through direct testing.


Expected Output
Result:
PASS
PARTIAL
FAIL
Evidence:
Observed Computer Use capabilities.
Observed Computer Use limitations.
Observed relevance to workflow automation.


Repository Impact
This experiment represents the first direct evaluation of Computer Use as an automation pathway within MVP v0.2.
The outcome will be compared against:

- Browser Automation
- Foundry MCP
- Storage-based approaches
to determine future implementation priorities

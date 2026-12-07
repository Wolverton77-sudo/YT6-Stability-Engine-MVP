
AUTOMATION PATH COMPARISON
Status: Active
Version: MVP v0.2
Last Updated: 2026-12-07


Purpose
Compare the primary automation pathways identified during MVP v0.2 investigation.
The purpose of this document is to provide an evidence-based comparison of current automation candidates and establish a prioritised implementation sequence.


Scope
Automation Candidates:

- Foundry MCP
- Browser Automation
- Computer Use
Reference Documents:

- 048_FOUNDRY_MCP_DISCOVERY_REPORT.md
- 049_AGENT_TO_AGENT_INVESTIGATION.md
- 052_BROWSER_AUTOMATION_INVESTIGATION.md
- 053_COMPUTER_USE_INVESTIGATION.md
- 054_BROWSER_AUTOMATION_EXPERIMENT.md
- 055_COMPUTER_USE_EXPERIMENT.md


Evaluation Framework
Each candidate is evaluated against:

- Evidence Available
- Workflow Relevance
- Implementation Complexity
- Traceability Risk
- Expected Impact
- Current Maturity


Candidate A
Foundry MCP
Description:
Foundry-native Model Context Protocol integration.
Current Evidence:

- MCP infrastructure verified
- Foundry MCP Server verified
- Authentication model verified
- Remote endpoint model verified
Evidence Level:
High


Workflow Relevance:
High
Reason:
Potential direct integration pathway.


Implementation Complexity:
Unknown
Reason:
Agent-to-agent communication remains unverified.


Traceability Risk:
Low
Reason:
Foundry-native infrastructure.


Expected Impact:
High
Reason:
Could support workflow integration.


Current Status:
Investigation Complete
Implementation Not Started


Candidate B
Browser Automation
Description:
Browser-based workflow execution.
Current Evidence:

- Tool available
- Purpose documented
- Experiment defined
Evidence Level:
Moderate


Workflow Relevance:
High
Reason:
Targets navigation and workflow activities.


Implementation Complexity:
Moderate
Reason:
Likely dependent on workflow configuration.


Traceability Risk:
Moderate
Reason:
Workflow actions require validation.


Expected Impact:
High
Reason:
Could reduce repeated manual interactions.


Current Status:
Experiment Ready


Candidate C
Computer Use
Description:
Application and system interaction capability.
Current Evidence:

- Tool available
- Investigation completed
- Experiment defined
Evidence Level:
Moderate


Workflow Relevance:
High
Reason:
Potentially broader workflow scope than Browser Automation.


Implementation Complexity:
Moderate to High
Reason:
Capabilities not yet validated.


Traceability Risk:
Moderate
Reason:
Automation behaviour not yet observed.


Expected Impact:
High
Reason:
Potential workflow execution capability.


Current Status:
Experiment Ready


Comparative Summary
Category	Foundry MCP	Browser Automation	Computer Use
Evidence Available	High	Moderate	Moderate
Workflow Relevance	High	High	High
Complexity	Unknown	Moderate	Moderate-High
Traceability Risk	Low	Moderate	Moderate
Implementation Readiness	Moderate	High	High
Validation Status	Discovery Complete	Experiment Ready	Experiment Ready



Priority Assessment
Priority 1
Browser Automation
Reason:

- Direct workflow relevance
- Experiment already defined
- Lowest barrier to practical testing


Priority 2
Computer Use
Reason:

- Potentially broader capabilities
- Suitable comparison candidate


Priority 3
Foundry MCP
Reason:

- Strongest architectural potential
- Largest remaining uncertainties


Recommended Sequence
Step 1
Execute Browser Automation experiment.


Step 2
Execute Computer Use experiment.


Step 3
Compare experimental outcomes.


Step 4
Reassess Foundry MCP integration options.


Current Assessment
The repository possesses sufficient evidence to begin practical experimentation.
Additional planning is unlikely to provide the same value as direct testing.
The preferred strategy is:
Investigation ↓ Experiment ↓ Comparison ↓ Implementation Decision


Conclusion
Three viable automation pathways have been identified.
Browser Automation currently represents the most accessible experimental path.
Computer Use represents the most interesting comparative path.
Foundry MCP remains the most architecturally promising path but requires further technical validation before implementation decisions can be made.
End Comparison.

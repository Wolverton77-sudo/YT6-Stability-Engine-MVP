
COMPUTER USE COMPATIBILITY RESULT
Status: Complete
Experiment ID: EXP_003
Version: MVP v0.2
Execution Date: 2026-12-07


Purpose
Document the first execution attempt involving the Computer Use capability within Azure AI Foundry.
This record captures compatibility observations, identified constraints, and experiment outcomes resulting from direct interaction with the tool.


Experiment Reference
Experiment:
EXP_003
Source Document:
055_COMPUTER_USE_EXPERIMENT.md
Execution Record:
059_COMPUTER_USE_EXECUTION_RECORD.md


Experiment Objective
Determine whether Computer Use represents a viable automation pathway for reducing manual workflow actions within the YT6 Stability Engine.


Execution Summary
Experiment Phase:
Compatibility Verification
Status:
Complete
Result:
PARTIAL


Observed Behaviour
Observation:
Computer Use was listed as an available tool within the Foundry Tool Catalog.
Status:
Verified


Observation:
Computer Use could not be selected for use with the current model.
Status:
Verified


Observed Message:
Computer Use does not work with this model.
Select another model.
Status:
Verified


Current Model
Model:
DeepSeek-V4.1-Flash-1017
Status:
Active


Compatibility Assessment
Result:
Not Compatible
Assessment:
Computer Use cannot currently be evaluated using the existing Runner configuration because the selected model does not support the capability.


Evidence Collected
Verified Evidence:

- Computer Use exists in the Foundry Tool Catalog.
- Computer Use is not universally available across models.
- Current Runner model is unsupported.
- Model compatibility is required before configuration can continue.


Key Discoveries
Discovery 1
Computer Use is model-dependent.
Status:
Verified
Impact:
Tool availability depends upon model selection.


Discovery 2
Computer Use cannot currently be configured under the existing Runner architecture.
Status:
Verified
Impact:
Further testing requires model migration or creation of a separate compatible test agent.


Discovery 3
Model compatibility represents an implementation constraint.
Status:
Verified
Impact:
Compatibility validation should be included in future tool evaluations.


Success Criteria Review
Criterion:
Computer Use discovered.
Result:
PASS


Criterion:
Computer Use availability confirmed.
Result:
PASS


Criterion:
Computer Use configured successfully.
Result:
FAIL


Criterion:
Computer Use operational testing completed.
Result:
NOT TESTED


Experiment Classification
Final Result:
PARTIAL
Reason:
The experiment successfully identified a model compatibility constraint but did not progress to configuration or operational testing.


Comparison Against Browser Automation
Browser Automation:

- Available under current model
- Configuration accessible
- Deployment path accessible
Computer Use:

- Available in catalog
- Blocked by model compatibility
Current Assessment:
Browser Automation demonstrates greater implementation readiness within the current environment.


Recommended Next Action
Identify a model that supports Computer Use and determine whether:

- Existing Runner should migrate models, or
- A dedicated Computer Use test agent should be created.
Perform follow-up testing only after compatibility requirements are satisfied.


Conclusion
EXP_003 established that Computer Use is subject to model compatibility requirements and cannot currently be evaluated using the existing DeepSeek-V4.1-Flash-1017 Runner configuration.
The experiment produced a valid partial result and identified a concrete technical constraint affecting future automation investigations.
End Record.

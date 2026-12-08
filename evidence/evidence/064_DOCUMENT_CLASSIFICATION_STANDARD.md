
DOCUMENT CLASSIFICATION STANDARD
Status: Active
Version: MVP v0.2
Last Updated: 2026-12-07


Purpose
Define the official document classification system used throughout the YT6 Stability Engine repository.
This standard establishes how repository documents are categorized, structured, interpreted, and maintained across planning, discovery, validation, experimentation, and operational activities.


Core Principle
Every repository document should belong to a clearly defined document class.
Document classes exist to:

- Improve navigation
- Improve traceability
- Improve reviewability
- Improve consistency
- Reduce classification ambiguity


Classification Hierarchy
The YT6 repository organizes documents into the following classes:

1. Planning Documents
2. Investigation Documents
3. Experiment Documents
4. Execution Records
5. Validation Documents
6. Summary Documents
7. Standards Documents
8. Programme Documents


Planning Documents
Purpose:
Define future intentions, objectives, strategies, and implementation plans.
Examples:

- Roadmaps
- Strategies
- Plans
- Specifications
- Feasibility Assessments
Typical Status:
Planned Active
Repository Examples:
040–045


Investigation Documents
Purpose:
Investigate capabilities, technologies, systems, behaviours, or constraints.
Examples:

- Discovery Reports
- Capability Investigations
- Technical Explorations
Typical Status:
Active Complete
Repository Examples:
047 048 049 052 053


Experiment Documents
Purpose:
Define experiments prior to execution.
Examples:

- Experiment Definitions
- Test Plans
- Evaluation Procedures
Typical Status:
Planned Active
Repository Examples:
050 054 055


Execution Records
Purpose:
Document results obtained from actual experiment execution.
Examples:

- Execution Records
- Deployment Results
- Configuration Findings
Typical Status:
Complete
Repository Examples:
058 059 060 061


Validation Documents
Purpose:
Verify whether requirements, claims, hypotheses, or objectives have been achieved.
Examples:

- Validation Reports
- Acceptance Records
- Verification Reviews
Typical Status:
Complete
Repository Examples:
036


Summary Documents
Purpose:
Provide consolidated overviews of completed work.
Examples:

- Discovery Summaries
- Milestone Reviews
- Phase Reports
Typical Status:
Complete
Repository Examples:
062


Standards Documents
Purpose:
Define repository operating rules and quality requirements.
Examples:

- Output Standards
- Naming Standards
- Classification Standards
Typical Status:
Active
Repository Examples:
064 065


Programme Documents
Purpose:
Provide programme-level status, governance, reporting, and strategic oversight.
Examples:

- Programme Reports
- Status Reports
- Governance Reviews
Typical Status:
Active
Repository Examples:
063


Classification Rules
Rule 1
Every document should belong to one primary classification.


Rule 2
A document may support multiple purposes but should only have one primary class.


Rule 3
Document classification should be identifiable from document purpose.


Rule 4
Classification should remain stable after publication unless the document is substantially rewritten.


Status Rules
Document classes are independent of status.
Example:
An Investigation Document may be:

- Planned
- Active
- Complete
- Blocked
Likewise for all document types.


Naming Guidance
Preferred naming pattern:
Subject + Purpose
Examples:

- MCP_DISCOVERY_REPORT
- COMPUTER_USE_INVESTIGATION
- AUTOMATION_EXPERIMENT
- DEPLOYMENT_RESULT
- STATUS_REPORT
The document name should reflect its classification where practical.


Repository Mapping
Current Repository Structure:
Planning 040–045
Investigation 047–049 052–053
Experiment 050 054–055
Execution 058–061
Summary 062
Programme 063
Standards 064–065
Validation 036


Benefits
The classification system provides:

- Consistent repository structure
- Easier navigation
- Improved reviewer understanding
- Better evidence traceability
- Reduced documentation drift


Conclusion
This classification standard establishes the official document taxonomy used within the YT6 Stability Engine repository.
All future repository documents should align with one of the defined classes to preserve consistency, traceability, and maintainability.
End Standard.

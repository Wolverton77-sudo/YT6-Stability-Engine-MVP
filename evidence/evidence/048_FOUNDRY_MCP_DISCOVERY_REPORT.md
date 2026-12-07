
FOUNDRY MCP DISCOVERY REPORT
Status: Active
Version: MVP v0.2
Last Updated: 2026-12-07


Purpose
Document verified discoveries relating to Model Context Protocol (MCP) capabilities observed within Azure AI Foundry during MVP v0.2 investigation.
This report records confirmed platform observations and distinguishes verified capabilities from assumptions.


Investigation Context
Project:
YT6 Stability Engine MVP
Automation Objective:
Runner ↓ Reviewer
workflow automation
Investigation Area:
Azure AI Foundry Toolbox and MCP capabilities
Date:
2026-12-07


Discovery Summary
The investigation identified the presence of Microsoft Foundry MCP functionality within the Foundry Toolbox ecosystem.
Observed capabilities indicate support for authenticated remote MCP connections and shared tool infrastructure.
The investigation did not yet confirm direct Runner → Reviewer agent orchestration.


Verified Discovery 1
Foundry MCP Server Available
Status:
Verified
Observation:
Foundry Toolbox catalog includes:
Foundry MCP Server (preview)
Assessment:
Confirmed
Impact:
Provides a Foundry-native MCP integration option.


Verified Discovery 2
MCP Connection Model
Status:
Verified
Observation:
The Foundry MCP Server requests:

- Name
- Remote MCP Server Endpoint
- Authentication
- Audience
Assessment:
Confirmed
Impact:
Indicates support for authenticated remote service integration.


Verified Discovery 3
Authentication Support
Status:
Verified
Observed Authentication Options:

- OAuth
- Identity Passthrough
- Managed OAuth
- Custom OAuth
Assessment:
Confirmed
Impact:
Supports enterprise integration and secure service communication.


Verified Discovery 4
Toolbox Infrastructure
Status:
Verified
Observation:
Toolboxes are supported within Foundry and can host tool integrations.
Assessment:
Confirmed
Impact:
Potential foundation for workflow automation.


Verified Discovery 5
MCP Ecosystem Availability
Status:
Verified
Observed MCP Integrations Include:

- GitHub
- Teams
- Mail
- Calendar
- Word
- Dataverse
- Azure Cosmos DB
- Azure SQL
- Azure Managed Redis
- Foundry MCP Server
Assessment:
Confirmed
Impact:
Demonstrates broad ecosystem integration capability.


Verified Discovery 6
Storage-Oriented MCP Options
Status:
Verified
Observed Services:

- Azure Cosmos DB
- Azure Managed Redis
- Azure SQL
- PostgreSQL
Assessment:
Confirmed
Potential Use:
Persistent benchmark artifact storage.


Verified Discovery 7
GitHub MCP Availability
Status:
Verified
Observation:
GitHub integration is available through Toolbox.
Potential Use:

- Run record storage
- Evidence storage
- Review record storage
- Feedback record storage
Assessment:
Possible future automation pathway.


Unverified Capabilities
The following remain unconfirmed.


Agent-to-Agent Invocation
Status:
Unverified
Question:
Can one Foundry agent directly invoke another agent?
Result:
No direct evidence yet collected.


Runner → Reviewer Automation
Status:
Unverified
Question:
Can Runner automatically hand benchmark output to Reviewer?
Result:
No direct evidence yet collected.


Artifact Transfer Automation
Status:
Unverified
Question:
Can benchmark artifacts be automatically transferred between agents?
Result:
No direct evidence yet collected.


Workflow Orchestration
Status:
Unverified
Question:
Can Foundry manage benchmark execution workflows without operator intervention?
Result:
No direct evidence yet collected.


Architectural Implications
Prior Assumption:
Runner ↓ Anthony ↓ Reviewer
Current Possibility:
Runner ↓ Toolbox / MCP Layer ↓ Reviewer
Status:
Conceptually plausible
Not yet validated.


Risk Assessment
Current Risk:
Medium
Reason:
Automation infrastructure exists but agent-to-agent capability remains unverified.
Primary Unknown:
Direct interaction between benchmark agents.


Most Significant Discovery
The most important finding is not the existence of individual tools.
The most important finding is the presence of:
Foundry MCP Server (preview)
combined with:

- Toolbox infrastructure
- Remote endpoint support
- Enterprise authentication models
These capabilities suggest a realistic route toward workflow automation within the Foundry ecosystem.


Recommended Next Investigation
Investigate whether Foundry MCP supports:

- agent management
- agent discovery
- agent invocation
- workflow orchestration
- artifact exchange
Objective:
Determine whether Runner → Reviewer automation can be implemented directly inside Foundry.


Conclusion
Azure AI Foundry contains a mature MCP and Toolbox ecosystem capable of authenticated integrations and tool sharing.
Evidence supports continued investigation of workflow automation.
Direct Runner → Reviewer agent orchestration remains unverified and represents the highest-priority unresolved question for MVP v0.2.
End Report.

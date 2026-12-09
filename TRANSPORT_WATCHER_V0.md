
Transport Watcher V0
Status
Draft
Purpose
Define the minimum watcher logic required to support automated artifact transport between the Runner, Reviewer, and Evidence Agent.
The watcher does not interpret artifacts.
The watcher does not modify artifacts.
The watcher only detects artifacts and initiates transport.


Design Principle
Artifacts are created by agents.
Artifacts are moved by the transport layer.
Artifacts are preserved by the repository.
The watcher only observes and triggers movement.


Watcher Scope
The watcher is responsible for:

- detecting new artifacts
- identifying artifact location
- initiating transport
- recording transport activity
The watcher is not responsible for:

- reviewing artifacts
- generating evidence
- modifying content
- scoring results


Execution Artifact Watcher
Watch Location:
/artifacts/execution
Trigger:
New execution artifact detected.
Action:
execution_record.json
↓
Transport Layer
↓
Reviewer
Expected Result:
review_record.json created.


Review Artifact Watcher
Watch Location:
/artifacts/review
Trigger:
New review artifact detected.
Action:
review_record.json
↓
Transport Layer
↓
Evidence Agent
Expected Result:
evidence_record.json created.


Evidence Artifact Watcher
Watch Location:
/artifacts/evidence
Trigger:
New evidence artifact detected.
Action:
Record completion.
Update transport log.
No further processing required.


Watcher Flow
Scenario
↓
Runner
↓
execution_record.json
↓
Execution Watcher
↓
Reviewer
↓
review_record.json
↓
Review Watcher
↓
Evidence Agent
↓
evidence_record.json
↓
Evidence Watcher
↓
Transport Complete


Transport Logging
Each watcher action must generate a transport log entry.
Required Fields:

- timestamp
- artifact
- source
- destination
- status
Purpose:
Provide traceable evidence of artifact movement.


Failure Conditions
WF-001
Artifact Missing
Result:
FAIL


WF-002
Artifact Unreadable
Result:
FAIL


WF-003
Transport Failure
Result:
FAIL


WF-004
Destination

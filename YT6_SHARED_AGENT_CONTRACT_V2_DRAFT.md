# YT6 Shared Agent Contract V2

## Document Control

Document: YT6_SHARED_AGENT_CONTRACT_V2_DRAFT.md
Status: DRAFT / NOT VALIDATED
Project: YT6 Stability Engine
Organisation: YT6 Clarity Systems Ltd

Applicable Components:
- YT6 Benchmark Runner
- YT6 Evidence Reviewer
- YT6 Evidence Agent
- Contract Transformation Layer

Implementation Status: NOT AUTHORISED

---

## 1. Purpose

Establish a common interface contract for YT6's three
core agents while preserving their separate responsibilities.

The contract shall support:

- Deterministic processing
- Evidence integrity
- Traceability
- Explicit uncertainty
- Compatibility validation
- Safe automated handoffs
- Human oversight

Core Principle:

No agent may manufacture information to satisfy another
agent's requirements.

---

## 2. Agent Responsibilities

### 2.1 Benchmark Runner

The Runner SHALL:

1. Execute supplied benchmark instructions without
   altering prompts.
2. Preserve turn order.
3. Record actual model responses.
4. Record execution status.
5. Preserve Run and Task identifiers.
6. Generate a structured Run Record.

The Runner SHALL NOT:

- Score benchmark quality.
- Produce Reviewer conclusions.
- Invent missing responses.
- Modify historical execution evidence.

### 2.2 Evidence Reviewer

The Reviewer SHALL:

1. Consume recorded Runner output.
2. Evaluate execution integrity.
3. Evaluate response completeness where evidence permits.
4. Assess traceability.
5. Generate findings and review notes.
6. Record uncertainty and missing information.
7. Produce a structured Review Record.

The Reviewer SHALL NOT:

- Execute benchmark tasks.
- Modify Runner evidence.
- Invent numerical scores.
- Claim factual accuracy without sufficient evidence.
- Convert uncertainty into approval.

### 2.3 Evidence Agent

The Evidence Agent SHALL:

1. Validate submitted evidence inputs.
2. Verify required fields.
3. Verify traceability.
4. Preserve original Runner and Reviewer records.
5. Produce evidence, validation and audit statuses.
6. Generate evidence records only when requirements
   are satisfied.

The

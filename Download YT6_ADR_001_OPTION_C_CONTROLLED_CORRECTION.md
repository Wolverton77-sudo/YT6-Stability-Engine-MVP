# YT6 ADR 001: Option C Controlled Correction and Feedback

## Document Control

* **Project:** YT6 Stability Engine
* **Organisation:** YT6 Clarity Systems Ltd
* **Decision ID:** ADR\_001
* **Status:** PROPOSED / NOT YET VALIDATED
* **Implementation:** NOT AUTHORISED
* **Purpose:** Permanent, evidence-led architectural decision history

## 1\. Purpose

## Record the architectural reasoning for advancing Option C, the Contract Transformation Layer, with a proposed controlled correction and feedback mechanism. Preserve the decision origins for future developers, reviewers and researchers.

## 2\. Original Engineering Problem

## RUN\_024 documented Reviewer-to-Evidence Agent contract incompatibility, including conditional versus mandatory review scores, timestamp naming, absent runner output, and conflicting review status and decision enumerations. Successful transport did not establish successful downstream validation.

## 3\. Supporting Evidence

* RUN\_024: documented contract-validation failure boundary.
* RUN\_025: initial compatibility-detection simulation.
* RUN\_026: repeated assessments supported consistency for the tested artifact.
* RUN\_027: three-artifact variability testing, cross-execution matching output hashes, controlled blocking, and later four-artifact independent contract reporting.

## These observations do not demonstrate a complete Evidence Agent integration or a successful positive-path submission.

## 4\. Architectural Alternatives

### Option A: Expand Reviewer outputs

Require all downstream fields from the Reviewer. **Not preferred:** may pressure unsupported data generation.

### Option B: Relax Evidence Agent requirements

Permit more incomplete submissions. **Not preferred:** may weaken validation guarantees.

### Option C: Contract Transformation Layer

Validate compatibility before handoff without changing source evidence. **Preferred for further validation:** introduces additional complexity.

### Option D: Shared canonical contract redesign

## Version and reconcile interfaces across agents. **Potential complementary V2 direction:** broader migration impact.

## 5\. Proposed Architectural Position

TASK → RUNNER → REVIEWER → CONTRACT TRANSFORMATION LAYER → EVIDENCE AGENT → EVIDENCE INDEX

## The transformation layer observes, validates and reports. It must not modify Runner or Reviewer artifacts or create Evidence Agent records. This remains a proposed architecture, not a demonstrated end-to-end pipeline.

## 6\. Controlled Correction Principle

## **Correct the process, never rewrite the evidence.** A correctable structural defect may generate a separate correction request. Original artifacts remain immutable. Any subsequent artifact must have its own identifier, source link, version, validation outcome and preserved provenance.

## 7\. Failure Categories

* **Structural defect:** Record schema violation; consider a separately validated correction.
* **Missing evidence:** Preserve absence; defer or request a new execution.
* **Non-computable score:** Do not invent a number.
* **Unsupported capability claim:** Record claim and verification limitation.
* **Downstream incompatibility:** Block submission and report exact deficiencies.

## Do not treat every incompatibility as repairable.

## 8\. Proposed Feedback Mechanism

## A correction request should record `correction\_request\_id`, `source\_run\_id`, optional `source\_review\_id`, `deficiency\_category`, `observed\_deficiency`, `requested\_action`, `correction\_status`, and a resulting artifact reference if one exists. Requests are advisory until authorised and must distinguish observation from recommendation.

## 9\. Retry and Stopping Rules

* Every retry requires a documented reason and source reference.
* Identical unsuccessful corrections must not loop indefinitely.
* Preserve unresolved ambiguity.
* Escalate repeated failure to a controlled stop and human review.
* **Exact retry limits: UNRESOLVED.**

\---

## 10\. Shared V2 Scoring Proposal

## Propose `review\_score` as a number or `null`, accompanied by `score\_status` of `COMPUTED` or `NOT\_COMPUTABLE`. A score must be derived only from sufficient evidence and an approved framework. Existing V1 schemas do not yet authorise this representation.

## 11\. Independent Validation Conditions

## Report `alignment\_schema\_compatible`, `evidence\_fields\_compatible`, and `evidence\_ready` independently. Proposed gate rule: `submission\_allowed = alignment\_schema\_compatible and evidence\_fields\_compatible and evidence\_ready`. The Evidence Agent V1 `timestamp` requirement must not be silently equated with Runner `timestamp\_utc`.

## 12\. Evidence Integrity Requirements

## Preserve source files, original identifiers and provenance; prevent silent overwrites; report absent values honestly; and record source SHA-256 hashes where appropriate. A matched hash proves equality of the compared bytes, not the truth of model-generated capability claims.

## 13\. Traceability

## Intended chain: TASK → RUN → REVIEW → EVIDENCE → INDEX. Verify each existing link before advancing. A downstream record must not be asserted to exist before it is created and checked. Full-chain validation timing remains an open design decision.

## 14\. Determinism

## Test decision consistency, deficiency consistency, structural consistency, source integrity and, when required, byte-for-byte reproducibility. Account explicitly for variable timestamps and generated identifiers. Do not generalise a result from a limited fixture set to all inputs.

## 15\. Outstanding Decisions

* Reviewer status and decision enumerations: **UNRESOLVED**.
* Non-computable score representation and downstream handling: **PROPOSED**.
* Timestamp field semantics and versioned mapping: **UNRESOLVED**.
* Evidence submission record structure: **UNRESOLVED**.
* Retry limits: **UNRESOLVED**.
* Positive-path gate acceptance: **PENDING**.
* Actual Evidence Agent integration: **PENDING**.

\---

## 16\. Acceptance Criteria

## Before controlled integration approval: (1) approve a versioned shared contract; (2) reconcile fields and enumerations; (3) preserve originals; (4) trace correction requests; (5) forbid fabrication; (6) pass negative-path tests; (7) pass positive-path tests; (8) demonstrate retry stopping; (9) verify source integrity; and (10) document regression behaviour.

## 17\. Deployment Restriction

## **This ADR does not authorise changes to live Microsoft Foundry agent instructions, V1 schemas or historical artifacts.** Separate approval and observed validation are required before deployment.

## 18\. Decision History

* Initial preference: Option C, as recorded in the preliminary option-selection work.
* Current direction: Advance Option C for design and validation, with controlled correction proposed.
* Decision status: **PROPOSED**.
* Implementation approval: **NOT GRANTED**.

## Future amendments must record what changed, why, supporting evidence, validation and approval status.

## 19\. Engineering Conclusion

Option C offers a testable route to preserving evidence while managing incompatible contracts. Controlled correction may extend this design without rewriting historical records, but successful positive-path handoff and real Evidence Agent integration remain unverified.

**ADR Status: PROPOSED / NOT YET VALIDATED**  
**RUN\_027 Status: IN PROGRESS**

Never lose the human in the engineering.  
**The evidence gets the last vote.**


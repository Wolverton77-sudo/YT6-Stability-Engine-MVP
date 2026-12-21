# YT6 V2 DECISION 002: DEFER Handling

## Document Control

Project: YT6 Stability Engine
Organisation: YT6 Clarity Systems Ltd

Decision ID: YT6_V2_DECISION_002

Status: PROPOSED / NOT VALIDATED

Implementation: NOT AUTHORISED

Related Architecture:
Option C - Contract Transformation Layer

Related Record:
YT6_ADR_001_OPTION_C_CONTROLLED_CORRECTION.md

---

## 1. Purpose

Define how YT6 should handle a Reviewer decision
of DEFER without losing evidence or incorrectly
approving a benchmark outcome.

The decision establishes a distinction between:

- Preserving evidence.
- Approving an outcome.
- Authorising downstream processing.

Core Principle:


# VALIDATOR_EXECUTION_001

## Date

2026-12-11

## Objective

Validate operation of the YT6 Evidence Validator against both valid and intentionally invalid evidence artifacts.

## Environment

Python Version: 3.14.11

Dependency Installed:

jsonschema

## PASS TEST

Command:

python "validate-evidence (2).py" "yt6-evidence.example.json"

Result:

PASS: yt6-evidence.example.json conforms to YT6 Evidence Schema v0.1

Status:

PASS

## FAIL TEST

Command:

python "validate-evidence (2).py" "yt6-evidence.invalid.example.json"

Result:

FAIL: yt6-evidence.invalid.example.json does not conform to YT6 Evidence Schema v0.1

Violation 1:

$.classifications[0].confidence:
'certain' is not one of ['low', 'medium', 'high', None]

Violation 2:

$.classifications[0].primary_classification:
'Z' is not one of ['A', 'B', 'C', 'D', None]

Violation 3:

$.classifications[0].primary_classification:
'Z' is not one of ['A', 'B', 'C', 'D']

Status:

FAIL

## Observation

The validator successfully accepted a valid evidence artifact and rejected an invalid evidence artifact with schema-specific error reporting.

## Outcome

Validator operational.

PASS behaviour confirmed.

FAIL behaviour confirmed.

Schema enforcement confirmed.

## Status

VALIDATED

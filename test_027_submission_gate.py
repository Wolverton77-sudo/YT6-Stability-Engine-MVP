import json
import hashlib
from datetime import datetime
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


# ============================================================
# YT6 RUN_027
# Contract Transformation Layer
# Strict required-field value validation
#
# This is a controlled local test.
# The actual Evidence Agent is NOT executed.
# Source artifacts must remain unchanged.
# ============================================================


BASE_DIR = Path(__file__).resolve().parent

SCHEMA_PATH = (
    BASE_DIR
    / "schemas"
    / "reviewer_evidence_alignment.schema.json"
)

RUN_DIR = (
    BASE_DIR
    / "artifacts"
    / "test_021"
    / "RUN_EA85C265"
)

REVIEW_FILES = [
    RUN_DIR / "review_record.json",
    RUN_DIR / "review_record_v2.json",
    BASE_DIR / "test_027_review_fixture_003.json",
    BASE_DIR / "test_027_alignment_fixture_004.json",
]

EVIDENCE_REQUIRED = [
    "run_id",
    "task_id",
    "timestamp",
    "runner_output",
    "review_id",
    "review_status",
    "review_score",
    "review_decision",
]

# Proposed strict value-validation rules for RUN_027.
# These are local gate rules, not a verified complete
# Evidence Agent input schema.

ALLOWED_REVIEW_STATUS = {
    "COMPLETE",
    "BLOCKED",
}

ALLOWED_REVIEW_DECISION = {
    "PASS",
    "PARTIAL",
    "FAIL",
}


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def evidence_processing(record):
    # Test-only stub.
    # This does NOT execute the actual Evidence Agent.
    return {
        "evidence_status": "PROCESSED"
    }


def valid_timestamp(value):
    if not isinstance(value, str):
        return False

    if not value.strip():
        return False

    try:
        parsed = datetime.fromisoformat(
            value.replace("Z", "+00:00")
        )
        return parsed.tzinfo is not None
    except ValueError:
        return False


def validate_field_value(field, value):

    if field == "timestamp":
        return valid_timestamp(value)

    if field == "review_score":
        return (
            type(value) in (int, float)
            and 0 <= value <= 100
        )

    if field == "review_status":
        return (
            isinstance(value, str)
            and value in ALLOWED_REVIEW_STATUS
        )

    if field == "review_decision":
        return (
            isinstance(value, str)
            and value in ALLOWED_REVIEW_DECISION
        )

    # Remaining required fields must be
    # non-empty strings.

    return (
        isinstance(value, str)
        and bool(value.strip())
    )


def assess(record, validator):

    # CONDITION 1:
    # Alignment schema compatibility.

    errors = list(
        validator.iter_errors(record)
    )

    alignment_schema_compatible = not errors

    # CONDITION 2A:
    # Evidence Agent required-field presence.

    missing = [
        field
        for field in EVIDENCE_REQUIRED
        if field not in record
    ]

    evidence_fields_present = not missing

    # CONDITION 2B:
    # Required-field value validation.

    invalid_values = []

    for field in EVIDENCE_REQUIRED:

        if field not in record:
            continue

        if not validate_field_value(
            field,
            record[field]
        ):
            invalid_values.append(field)

    evidence_values_valid = not invalid_values

    evidence_fields_compatible = (
        evidence_fields_present
        and evidence_values_valid
    )

    # CONDITION 3:
    # Explicit evidence readiness.

    evidence_ready = (
        record.get("evidence_ready") is True
    )

    # Combined compatibility.

    compatible = (
        alignment_schema_compatible
        and evidence_fields_compatible
    )

    # Submission requires all conditions.

    submission_allowed = (
        compatible
        and evidence_ready
    )

    return {
        "alignment_schema_compatible":
            alignment_schema_compatible,

        "evidence_fields_present":
            evidence_fields_present,

        "evidence_values_valid":
            evidence_values_valid,

        "evidence_fields_compatible":
            evidence_fields_compatible,

        "evidence_ready":
            evidence_ready,

        "contract_status": (
            "COMPATIBLE"
            if compatible
            else "INCOMPATIBLE"
        ),

        "submission_allowed":
            submission_allowed,

        "validation_errors":
            len(errors),

        "missing_fields":
            missing,

        "invalid_value_fields":
            invalid_values,
    }


def main():

    print(
        "YT6 RUN_027 STRICT FIELD VALIDATION TEST"
    )

    with open(
        SCHEMA_PATH,
        encoding="utf-8"
    ) as file:
        schema = json.load(file)

    Draft202012Validator.check_schema(schema)

    validator = Draft202012Validator(
        schema,
        format_checker=FormatChecker()
    )

    blocked_count = 0
    processed_count = 0
    error_count = 0

    for path in REVIEW_FILES:

        print()
        print("Artifact:", path.name)

        if not path.is_file():
            print("RESULT: ERROR - artifact missing")
            error_count += 1
            continue

        before = sha256(path)

        try:

            with open(
                path,
                encoding="utf-8"
            ) as file:
                record = json.load(file)

            assessment = assess(
                record,
                validator
            )

            print(
                "Alignment schema compatible:",
                assessment[
                    "alignment_schema_compatible"
                ]
            )

            print(
                "Evidence fields present:",
                assessment[
                    "evidence_fields_present"
                ]
            )

            print(
                "Evidence values valid:",
                assessment[
                    "evidence_values_valid"
                ]
            )

            print(
                "Evidence fields compatible:",
                assessment[
                    "evidence_fields_compatible"
                ]
            )

            print(
                "Evidence ready:",
                assessment["evidence_ready"]
            )

            print(
                "Contract status:",
                assessment["contract_status"]
            )

            print(
                "Missing fields:",
                assessment["missing_fields"]
            )

            print(
                "Invalid value fields:",
                assessment["invalid_value_fields"]
            )

            print(
                "Alignment validation errors:",
                assessment["validation_errors"]
            )

            if assessment["submission_allowed"]:

                evidence_processing(record)

                processed_count += 1

                print("GATE: ALLOWED")

            else:

                blocked_count += 1

                print("GATE: BLOCKED")

        except Exception as error:

            error_count += 1

            print("RESULT: ERROR")
            print("Details:", str(error))

        after = sha256(path)

        if before != after:

            error_count += 1

            print("SOURCE INTEGRITY: FAIL")

        else:

            print("SOURCE INTEGRITY: PASS")

    print()
    print("===================================")
    print("RUN_027 STRICT VALIDATION SUMMARY")
    print("===================================")

    print("Blocked:", blocked_count)
    print("Processed:", processed_count)
    print("Errors:", error_count)

    if (
        blocked_count == len(REVIEW_FILES)
        and processed_count == 0
        and error_count == 0
    ):

        print("STRICT VALIDATION TEST: PASS")

    else:

        print("STRICT VALIDATION TEST: FAIL")

    print("Actual Evidence Agent executed: NO")
    print("RUN_027 STATUS: IN PROGRESS")


if __name__ == "__main__":
    main()
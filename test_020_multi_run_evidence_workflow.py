import json
import hashlib
import uuid
from pathlib import Path
from datetime import datetime, timezone


# ============================================================
# YT6 STABILITY ENGINE
# MILESTONE_004 TEST_020
# MULTI-RUN EVIDENCE CONTINUITY
# ============================================================

TEST_ID = "TEST_020"

RUN_IDS = [
    "RUN_001",
    "RUN_002",
    "RUN_003"
]

BASE_DIR = Path(__file__).resolve().parent

EVIDENCE_ROOT = BASE_DIR / "test_020_evidence"


def timestamp_utc():
    return datetime.now(timezone.utc).isoformat()


def calculate_hash(data):
    return hashlib.sha256(data).hexdigest()


# ============================================================
# WORKFLOW EXECUTION
# ============================================================

def execute_workflow(run_id):

    # This is a deliberately minimal workflow operation.
    # Each invocation performs its own computation.

    input_values = [1, 2, 3, 4, 5]

    output_values = [
        value * 2 for value in input_values
    ]

    assert output_values == [2, 4, 6, 8, 10]

    evidence = {
        "test_id": TEST_ID,
        "run_id": run_id,
        "evidence_id": str(uuid.uuid4()),
        "execution_timestamp_utc": timestamp_utc(),
        "execution_status": "COMPLETE",
        "input_values": input_values,
        "output_values": output_values
    }

    return evidence


# ============================================================
# EVIDENCE PERSISTENCE
# ============================================================

def persist_evidence(evidence, directory):

    filename = evidence["run_id"] + "_evidence.json"

    path = directory / filename

    content = json.dumps(
        evidence,
        indent=2,
        sort_keys=True
    ).encode("utf-8")

    # Exclusive creation prevents accidental overwriting.

    with path.open("xb") as file:
        file.write(content)

    return path, calculate_hash(content)


# ============================================================
# EVIDENCE RETRIEVAL
# ============================================================

def retrieve_evidence(path):

    with path.open("rb") as file:
        content = file.read()

    evidence = json.loads(content.decode("utf-8"))

    return evidence, calculate_hash(content)


# ============================================================
# MULTI-RUN EXECUTION
# ============================================================

def main():

    print("TEST_020: MULTI-RUN EVIDENCE CONTINUITY")

    execution_id = str(uuid.uuid4())

    evidence_directory = (
        EVIDENCE_ROOT / execution_id
    )

    evidence_directory.mkdir(
        parents=True,
        exist_ok=False
    )

    persisted_records = []

    # --------------------------------------------------------
    # THREE INDEPENDENT WORKFLOW INVOCATIONS
    # --------------------------------------------------------

    for run_id in RUN_IDS:

        evidence = execute_workflow(run_id)

        assert evidence["execution_status"] == "COMPLETE"

        path, original_hash = persist_evidence(
            evidence,
            evidence_directory
        )

        persisted_records.append({
            "run_id": run_id,
            "path": path,
            "original_hash": original_hash,
            "original_evidence": evidence
        })

        print(f"{run_id}: COMPLETE")

    # --------------------------------------------------------
    # EVIDENCE RETRIEVAL AND VERIFICATION
    # --------------------------------------------------------

    retrieved_records = []

    for record in persisted_records:

        evidence, retrieved_hash = retrieve_evidence(
            record["path"]
        )

        assert (
            retrieved_hash == record["original_hash"]
        ), "Persisted evidence integrity failure"

        assert (
            evidence == record["original_evidence"]
        ), "Retrieved evidence does not match original"

        assert (
            evidence["run_id"] == record["run_id"]
        ), "Run identifier mismatch"

        assert (
            evidence["execution_status"] == "COMPLETE"
        ), "Execution status mismatch"

        assert (
            evidence["output_values"] ==
            [value * 2 for value in evidence["input_values"]]
        ), "Workflow output verification failure"

        retrieved_records.append(evidence)

    # --------------------------------------------------------
    # MULTI-RUN CONTINUITY VERIFICATION
    # --------------------------------------------------------

    assert len(retrieved_records) == 3

    retrieved_run_ids = [
        record["run_id"]
        for record in retrieved_records
    ]

    assert len(set(retrieved_run_ids)) == 3

    assert set(retrieved_run_ids) == set(RUN_IDS)

    evidence_ids = [
        record["evidence_id"]
        for record in retrieved_records
    ]

    assert len(set(evidence_ids)) == 3

    # Confirm all three files remain present.

    for record in persisted_records:
        assert record["path"].is_file()

    # --------------------------------------------------------
    # VERIFIED RESULTS
    # --------------------------------------------------------

    print(f"EVIDENCE_RECORDS: {len(retrieved_records)}")

    print("RUN_IDENTIFIERS_UNIQUE: PASS")

    print("EVIDENCE_CONTINUITY_CHECK: PASS")

    print("MULTI_RUN_CHECK: PASS")

    print(f"EVIDENCE_DIRECTORY: {evidence_directory}")


# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == "__main__":

    try:
        main()

    except Exception as error:

        print("MULTI_RUN_CHECK: FAIL")
        print(f"ERROR: {error}")

        raise SystemExit(1)

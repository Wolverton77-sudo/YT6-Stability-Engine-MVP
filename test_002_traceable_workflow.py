# TEST_002 Traceable Workflow Prototype

TRACE_ID = "TRACE_001"

runner_artifact = {
    "trace_id": TRACE_ID
}

reviewer_artifact = {
    "trace_id": TRACE_ID,
    "reviewed_artifact": runner_artifact
}

evidence_artifact = {
    "trace_id": TRACE_ID,
    "source_review": reviewer_artifact
}

result = evidence_artifact
print(result)
print(result)


import json


def retrieve_artifact():

    with open("trace_001_artifact.json", "r") as f:
        artifact = json.load(f)

    assert artifact["trace_id"] == "TRACE_001"
    assert artifact["runner_status"] == "COMPLETE"
    assert artifact["review_status"] == "REVIEWED"
    assert artifact["evidence_status"] == "RECORDED"

    return artifact


retrieved_artifact = retrieve_artifact()

print(retrieved_artifact)

print("RETRIEVAL_CHECK: PASS")

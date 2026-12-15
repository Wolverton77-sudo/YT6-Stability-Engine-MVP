import json


def load_artifact(filename):

    with open(filename, "r") as f:
        artifact = json.load(f)

    return artifact


artifact_001 = load_artifact("trace_001_artifact.json")
artifact_002 = load_artifact("trace_002_artifact.json")


assert artifact_001["artifact_id"] == "ARTIFACT_001"
assert artifact_001["trace_id"] == "TRACE_001"

assert artifact_002["artifact_id"] == "ARTIFACT_002"
assert artifact_002["trace_id"] == "TRACE_002"


artifact_collection = [
    artifact_001,
    artifact_002
]


assert len(artifact_collection) == 2


print("ARTIFACT_COLLECTION_SIZE:", len(artifact_collection))

print(artifact_collection)

print("ACCUMULATION_CHECK: PASS")

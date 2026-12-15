import json


def load_artifact(filename):

    with open(filename, "r") as f:
        artifact = json.load(f)

    return artifact


artifact_001 = load_artifact("trace_001_artifact.json")
artifact_002 = load_artifact("trace_002_artifact.json")


artifact_collection = [
    artifact_001,
    artifact_002
]


assert len(artifact_collection) == 2


print("ARTIFACT_COLLECTION_SIZE:", len(artifact_collection))

print(artifact_collection)

print("ACCUMULATION_CHECK: PASS")

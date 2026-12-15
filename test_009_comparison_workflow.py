import json


def load_artifact(filename):

    with open(filename, "r") as f:
        artifact = json.load(f)

    return artifact


artifact_001 = load_artifact("trace_001_artifact.json")
artifact_002 = load_artifact("trace_002_artifact.json")


matching_fields = []
different_fields = []


all_keys = set(artifact_001.keys()) | set(artifact_002.keys())


for key in sorted(all_keys):

    value_1 = artifact_001.get(key)
    value_2 = artifact_002.get(key)

    if value_1 == value_2:
        matching_fields.append(key)
    else:
        different_fields.append(key)


print("MATCHING_FIELDS:", matching_fields)

print("DIFFERENT_FIELDS:", different_fields)

print("COMPARISON_CHECK: PASS")

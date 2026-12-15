import json


def load_report(filename):

    with open(filename, "r") as f:
        report = json.load(f)

    return report


comparison_report = load_report("comparison_report.json")


assert "artifact_a" in comparison_report
assert "artifact_b" in comparison_report
assert "matching_fields" in comparison_report
assert "different_fields" in comparison_report


print("REPORT_ARTIFACT:", comparison_report["artifact_a"])
print("REPORT_ARTIFACT:", comparison_report["artifact_b"])

print("MATCHING_FIELDS:", comparison_report["matching_fields"])
print("DIFFERENT_FIELDS:", comparison_report["different_fields"])

print("REPORT

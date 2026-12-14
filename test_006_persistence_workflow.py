import asyncio
import json
import agent_framework


def runner_stage(trace_id):
    return {
        "trace_id": trace_id,
        "runner_status": "COMPLETE"
    }


def reviewer_stage(runner_artifact):
    return {
        "trace_id": runner_artifact["trace_id"],
        "runner_status": runner_artifact["runner_status"],
        "review_status": "REVIEWED"
    }


def evidence_stage(reviewer_artifact):
    return {
        "trace_id": reviewer_artifact["trace_id"],
        "runner_status": reviewer_artifact["runner_status"],
        "review_status": reviewer_artifact["review_status"],
        "evidence_status": "RECORDED"
    }


@agent_framework.workflow
async def persistence_workflow(message):

    runner_result = runner_stage(message)

    reviewer_result = reviewer_stage(runner_result)

    evidence_result = evidence_stage(reviewer_result)

    with open("trace_001_artifact.json", "w") as f:
        json.dump(evidence_result, f, indent=2)

    with open("trace_001_artifact.json", "r") as f:
        recovered_artifact = json.load(f)

    return recovered_artifact


trace_instance = persistence_workflow.build()

coro = trace_instance.run(message="TRACE_001")

result = asyncio.run(coro)

print(result)

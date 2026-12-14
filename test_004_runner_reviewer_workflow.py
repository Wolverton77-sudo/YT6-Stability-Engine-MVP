import asyncio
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


@agent_framework.workflow
async def runner_reviewer_workflow(message):

    runner_result = runner_stage(message)

    reviewer_result = reviewer_stage(runner_result)

    return reviewer_result


trace_instance = runner_reviewer_workflow.build()

coro = trace_instance.run(message="TRACE_001")

result = asyncio.run(coro)

print(result)

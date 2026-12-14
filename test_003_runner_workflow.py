import asyncio
import agent_framework


def runner_stage(trace_id):
    return {
        "trace_id": trace_id,
        "runner_status": "COMPLETE"
    }


@agent_framework.workflow
async def runner_workflow(message):

    runner_result = runner_stage(message)

    return runner_result


trace_instance = runner_workflow.build()

coro = trace_instance.run(message="TRACE_001")

result = asyncio.run(coro)

print(result)

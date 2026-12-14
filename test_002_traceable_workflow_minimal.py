import asyncio
import agent_framework


@agent_framework.workflow
async def traceable_workflow(message):
    return {
        "trace_id": message
    }


trace_instance = traceable_workflow.build()

coro = trace_instance.run(message="TRACE_001")

result = asyncio.run(coro)

print(result)

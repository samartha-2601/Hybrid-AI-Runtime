from app.tools.tool_router import (
    select_tool
)

from app.tools.tool_registry import (
    execute_tool
)

def execute_step(step: str):

    step_lower = step.lower()

    if (
        "latency" in step_lower
        or "analytics" in step_lower
        or "provider" in step_lower
    ):

        tool = "analytics"

    elif (
        "calculate" in step_lower
        or "average" in step_lower
        or "sum" in step_lower
    ):

        tool = "calculator"

    else:

        return {
            "tool": None,
            "result": "No tool required"
        }

    result = execute_tool(tool)

    return {
        "tool": tool,
        "result": result
    }
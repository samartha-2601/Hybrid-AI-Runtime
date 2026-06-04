from app.tools.tool_router import (
    select_tool
)

from app.tools.tool_registry import (
    execute_tool
)

from app.models.anthropic_model import (
    generate_with_anthropic
)


def execute_step(
    task: str,
    step: str
):

    selected_tool = select_tool(
        step
    )

    tool_output = execute_tool(
        selected_tool
    )

    prompt = f"""
Task:
{task}

Current Step:
{step}

Tool Selected:
{selected_tool}

Tool Output:
{tool_output}

Use the tool output as the source of truth.

If no tool output is available,
complete the step normally.

Complete only this step.
"""

    return generate_with_anthropic(
        prompt
    )
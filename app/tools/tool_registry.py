from app.tools.analytics_tool import (
    analytics_tool
)

from app.tools.calculator_tool import (
    calculator_tool
)

TOOLS = {
    "analytics": analytics_tool,
    "calculator": calculator_tool
}


def execute_tool(tool_name: str):

    if tool_name is None:
        return None

    tool = TOOLS.get(tool_name)

    if tool is None:
        return None

    return tool()
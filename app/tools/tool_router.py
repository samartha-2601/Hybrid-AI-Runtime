def select_tool(task: str):

    task_lower = task.lower()

    if "analytics" in task_lower:
        return "analytics"

    if "metrics" in task_lower:
        return "analytics"

    if "latency" in task_lower:
        return "analytics"

    return None
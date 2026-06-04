def select_tool(task: str):

    task_lower = task.lower()

    calculator_keywords = [
        "average",
        "calculate",
        "sum",
        "percentage",
        "latency"
    ]

    analytics_keywords = [
        "analytics",
        "metrics",
        "routing",
        "providers",
        "traffic"
    ]

    if any(
        keyword in task_lower
        for keyword in calculator_keywords
    ):
        return "calculator"

    if any(
        keyword in task_lower
        for keyword in analytics_keywords
    ):
        return "analytics"

    return None
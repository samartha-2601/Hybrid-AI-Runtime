def select_tool(task: str):

    task_lower = task.lower()

    calculator_keywords = [
        "calculate",
        "average",
        "sum",
        "total",
        "percentage"
    ]

    analytics_keywords = [
        "analytics",
        "metrics",
        "routing",
        "providers"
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
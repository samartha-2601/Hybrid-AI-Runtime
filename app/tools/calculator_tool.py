from app.analytics.metrics import (
    get_analytics
)


def calculator_tool():

    analytics = get_analytics()

    total_requests = analytics[
        "total_requests"
    ]

    average_latency = analytics[
        "average_latency_ms"
    ]

    overall_latency = 0

    if average_latency:

        overall_latency = round(
            sum(
                average_latency.values()
            )
            / len(
                average_latency
            ),
            2
        )

    return {
        "total_requests":
            total_requests,
        "overall_avg_latency":
            overall_latency
    }
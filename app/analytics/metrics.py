from datetime import datetime

request_metrics = []


def record_metric(
    provider: str,
    routing_reason: str,
    latency_ms: float
):
    request_metrics.append(
        {
            "provider": provider,
            "routing_reason": routing_reason,
            "latency_ms": latency_ms,
            "timestamp": datetime.utcnow().isoformat()
        }
    )

def get_analytics():

    total_requests = len(request_metrics)

    provider_usage = {}
    routing_reasons = {}

    latency_totals = {}
    latency_counts = {}

    for metric in request_metrics:

        provider = metric["provider"]
        reason = metric["routing_reason"]
        latency = metric["latency_ms"]

        provider_usage[provider] = (
            provider_usage.get(provider, 0) + 1
        )

        routing_reasons[reason] = (
            routing_reasons.get(reason, 0) + 1
        )

        latency_totals[provider] = (
            latency_totals.get(provider, 0)
            + latency
        )

        latency_counts[provider] = (
            latency_counts.get(provider, 0)
            + 1
        )

    average_latency = {}

    for provider in latency_totals:

        average_latency[provider] = round(
            latency_totals[provider]
            / latency_counts[provider],
            2
        )
    
    local_requests = 0

    for metric in request_metrics:

        if metric["provider"] == "ollama":
            local_requests += 1

    estimated_cost_saved = round(local_requests * 0.02, 2)

    return {
        "total_requests": total_requests,
        "provider_usage": provider_usage,
        "average_latency_ms": average_latency,
        "routing_reasons": routing_reasons, 
        "cost_savings": {"local_requests": local_requests, "estimated_dollars_saved": estimated_cost_saved}
    }
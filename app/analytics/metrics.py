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
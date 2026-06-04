from app.routing.provider_profiles import (
    PROVIDER_PROFILES
)


def route_prompt(prompt: str):

    prompt_lower = prompt.lower()

    coding_keywords = [
        "python",
        "javascript",
        "java",
        "sql",
        "api",
        "code",
        "bug",
        "function",
        "algorithm",
        "fastapi",
        "docker",
        "jwt"
    ]

    if any(
        keyword in prompt_lower
        for keyword in coding_keywords
    ):
        provider = "openai"
        reason = "coding_task"

    elif len(prompt) < 100:
        provider = "ollama"
        reason = "cost_optimized"

    else:
        provider = "anthropic"
        reason = "reasoning_optimized"

    profile = PROVIDER_PROFILES[provider]

    return {
        "provider": provider,
        "reason": reason,
        "estimated_cost": profile["cost_per_request"],
        "expected_latency_ms": profile[
            "expected_latency_ms"
        ],
        "deployment": profile["deployment"]
    }
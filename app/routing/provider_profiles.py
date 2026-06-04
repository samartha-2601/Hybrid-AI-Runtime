# app/routing/provider_profiles.py

PROVIDER_PROFILES = {
    "ollama": {
        "cost_per_request": 0.00,
        "expected_latency_ms": 5000,
        "capability_score": 6,
        "deployment": "local"
    },

    "openai": {
        "cost_per_request": 0.02,
        "expected_latency_ms": 3000,
        "capability_score": 9,
        "deployment": "cloud"
    },

    "anthropic": {
        "cost_per_request": 0.03,
        "expected_latency_ms": 3500,
        "capability_score": 10,
        "deployment": "cloud"
    }
}
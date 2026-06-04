def route_prompt(prompt: str) -> str:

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
        "program",
        "algorithm",
        "fastapi",
        "docker",
        "jwt"
    ]

    if any(keyword in prompt_lower for keyword in coding_keywords):
        return "openai"

    if len(prompt) < 100:
        return "ollama"

    return "anthropic"
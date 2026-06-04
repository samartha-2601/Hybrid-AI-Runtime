import requests
import os


def get_runtime_status():

    status = {}

    try:
        response = requests.get(
            "http://localhost:11434/api/tags",
            timeout=3
        )

        status["ollama"] = (
            "online"
            if response.status_code == 200
            else "offline"
        )

    except:
        status["ollama"] = "offline"

    status["openai"] = (
        "online"
        if os.getenv("OPENAI_API_KEY")
        else "offline"
    )

    status["anthropic"] = (
        "online"
        if os.getenv("ANTHROPIC_API_KEY")
        else "offline"
    )

    return status
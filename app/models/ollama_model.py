import requests


OLLAMA_URL = "http://127.0.0.1:11434/api/generate"


def generate_with_ollama(prompt: str) -> str:

    payload = {
        "model": "qwen2.5:3b",
        "prompt": prompt,
        "stream": False
    }

    print("\n=== OLLAMA REQUEST ===")
    print(payload)

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=120
    )

    print("\n=== STATUS ===")
    print(response.status_code)

    print("\n=== RESPONSE ===")
    print(response.text)

    response.raise_for_status()

    return response.json()["response"]
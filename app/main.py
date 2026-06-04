from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException

from app.schemas.generate import GenerateRequest

from app.routing.router import route_prompt

from app.models.ollama_model import generate_with_ollama
from app.models.openai_model import generate_with_openai
from app.models.anthropic_model import generate_with_anthropic


load_dotenv()

app = FastAPI(
    title="Hybrid AI Runtime"
)


@app.get("/")
def root():
    return {
        "message": "Hybrid AI Runtime is running"
    }


@app.post("/generate")
def generate(request: GenerateRequest):

    provider = route_prompt(request.prompt)

    try:

        if provider == "ollama":
            result = generate_with_ollama(request.prompt)

        elif provider == "openai":
            result = generate_with_openai(request.prompt)

        elif provider == "anthropic":
            result = generate_with_anthropic(request.prompt)

        else:
            raise HTTPException(
                status_code=400,
                detail="Unsupported provider"
            )

        return {
            "provider_selected": provider,
            "response": result
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
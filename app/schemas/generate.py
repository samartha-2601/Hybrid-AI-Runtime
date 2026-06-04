from pydantic import BaseModel


class GenerateRequest(BaseModel):
    provider: str
    prompt: str
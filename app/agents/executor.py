from app.models.anthropic_model import (
    generate_with_anthropic
)


def execute_step(
    task: str,
    step: str
):

    prompt = f"""
Task:
{task}

Current Step:
{step}

Complete only this step.
"""

    return generate_with_anthropic(
        prompt
    )
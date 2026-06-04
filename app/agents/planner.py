from app.models.openai_model import (
    generate_with_openai
)


def create_plan(task: str):

    planner_prompt = f"""
You are an AI planning system.

Break the task into 4-6 numbered steps.

Task:
{task}
"""

    plan_text = generate_with_openai(
        planner_prompt
    )

    return {
        "task": task,
        "plan_text": plan_text
    }
from app.models.openai_model import (
    generate_with_openai
)


def create_plan(task: str):

    planner_prompt = f"""
You are an AI planning system for a Hybrid AI Platform.

Generate 4-6 concise execution steps.

Rules:
- Keep each step under 15 words.
- Focus only on completing the user's task.
- Do not generate project plans.
- Do not generate implementation plans.
- Return only numbered steps.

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

def parse_plan_steps(
    plan_text: str
):

    steps = []

    for line in plan_text.split("\n"):

        line = line.strip()

        if line:
            steps.append(line)

    return steps
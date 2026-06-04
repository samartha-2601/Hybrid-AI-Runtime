import time
import json

from fastapi.middleware.cors import CORSMiddleware

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException

from app.schemas.generate import GenerateRequest

from app.routing.router import route_prompt

from app.models.ollama_model import generate_with_ollama
from app.models.openai_model import generate_with_openai
from app.models.anthropic_model import generate_with_anthropic

from app.agents.schemas import AgentRequest
from app.agents.planner import create_plan

from app.tools.tool_router import select_tool
from app.tools.analytics_tool import analytics_tool
from app.tools.tool_registry import execute_tool

from app.agents.step_router import (execute_step)


from app.agents.planner import (
    create_plan,
    parse_plan_steps
)

from app.services.status_service import (get_runtime_status)




from app.analytics.metrics import (
    record_metric,
    request_metrics, 
    get_analytics
)

load_dotenv()

app = FastAPI(
    title="Hybrid AI Runtime"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {
        "message": "Hybrid AI Runtime is running"
    }


@app.post("/generate")
def generate(request: GenerateRequest):

    routing_decision = route_prompt(request.prompt)

    provider = routing_decision["provider"]

    routing_reason = routing_decision["reason"]

    start_time = time.time()

    try:

        if provider == "ollama":
            result = generate_with_ollama(
                request.prompt
            )

        elif provider == "openai":
            result = generate_with_openai(
                request.prompt
            )

        elif provider == "anthropic":
            result = generate_with_anthropic(
                request.prompt
            )

        else:
            raise HTTPException(
                status_code=400,
                detail="Unsupported provider"
            )

        latency_ms = round(
            (time.time() - start_time) * 1000,
            2
        )

        record_metric(
            provider=provider,
            routing_reason=routing_reason,
            latency_ms=latency_ms
        )

        return {
            "provider_selected": provider,
            "routing_reason": routing_reason,
            "deployment": routing_decision["deployment"],
            "estimated_cost": routing_decision["estimated_cost"],
            "expected_latency_ms": routing_decision["expected_latency_ms"],
            "actual_latency_ms": latency_ms,
            "response": result
            
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
    
@app.post("/agent")
def run_agent(request: AgentRequest):

    plan_result = create_plan(request.task)

    plan_text = plan_result["plan_text"]

    steps = parse_plan_steps(plan_text)

    step_results = []

    for step in steps:

        result = execute_step(step)

        step_results.append(
            {
                "step": step,
                "tool_used": result["tool"],
                "result": result["result"]
            }
        )

    selected_tool = select_tool(request.task)

    tool_result = execute_tool(selected_tool)


    execution_prompt = f"""
Task:
{request.task}

Plan:
{plan_text}

Step Results:
{step_results}

Important:

Use the actual tool outputs from the
step results.

Do not invent calculations.

Do not fabricate analytics.

Base your answer only on the
provided tool results.


Tool Selected:
{selected_tool}

Tool Output:
{tool_result}

Use the step results and tool output
to create a final answer.

Do not repeat the plan.
Synthesize the findings.
"""

    routing_decision = route_prompt(
        execution_prompt
    )

    provider = routing_decision[
        "provider"
    ]

    if provider == "ollama":

        result = generate_with_ollama(
            execution_prompt
        )

    elif provider == "openai":

        result = generate_with_openai(
            execution_prompt
        )

    else:

        result = generate_with_anthropic(
            execution_prompt
        )

    return {
    "task": request.task,
    "generated_plan": plan_text,
    "step_results": step_results,
    "tool_selected": selected_tool,
    "provider_selected": provider,
    "routing_reason": routing_decision["reason"],
    "deployment": routing_decision["deployment"],
    "estimated_cost": routing_decision["estimated_cost"],
    "response": result
}


@app.get("/metrics")
def get_metrics():
    return request_metrics

@app.get("/analytics")
def analytics():
    return get_analytics()

@app.get("/status")
def runtime_status():

    return get_runtime_status()
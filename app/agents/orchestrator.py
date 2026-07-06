# app/agents/orchestrator.py

import json
from app.schemas.state import AppState
from app.llms.groq_llm import llm


def orchestrator_agent(state: AppState):
    topic = state["topic"]

    prompt = f"""
    You are a research planner.

    Break the following topic into 4-6 research subtasks.

    Topic:
    {topic}

    Return ONLY a JSON array.

    Example:
    [
      "Current applications",
      "Market size",
      "Major companies",
      "Challenges",
      "Future trends"
    ]
    """

    response = llm.invoke(prompt)

    try:
        subtasks = json.loads(response.content)
    except Exception:
        subtasks = [
            "Overview",
            "Applications",
            "Challenges",
            "Market Analysis",
            "Future Trends"
        ]

    state["subtasks"] = subtasks

    return state


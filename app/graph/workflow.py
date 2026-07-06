# app/graph/workflow.py

from langgraph.graph import StateGraph, END
from app.schemas.state import AppState

from app.agents.orchestrator import (
    orchestrator_agent,
)
from app.agents.researcher import (
    researcher_agent,
)
from app.agents.analyst import (
    analyst_agent,
)
from app.agents.writer import (
    writer_agent,
)
from app.agents.fact_checker import (
    fact_checker_agent,
)
from app.agents.human_approval import (
    human_approval_agent
)




def approval_router(state: AppState):
    if state.get("approved", False):
        return END

    return "writer"




def build_workflow():
    workflow = StateGraph(AppState)

    # Add nodes
    workflow.add_node(
        "orchestrator",
        orchestrator_agent
    )

    workflow.add_node(
        "researcher",
        researcher_agent
    )

    workflow.add_node(
        "analyst",
        analyst_agent
    )

    workflow.add_node(
        "writer",
        writer_agent
    )

    workflow.add_node(
        "fact_checker",
        fact_checker_agent
    )

    workflow.add_node(
        "human_approval",
        human_approval_agent
    )

    # Define flow
    workflow.set_entry_point(
        "orchestrator"
    )

    workflow.add_edge(
        "orchestrator",
        "researcher"
    )

    workflow.add_edge(
        "researcher",
        "analyst"
    )

    workflow.add_edge(
        "analyst",
        "writer"
    )

    workflow.add_edge(
        "writer",
        "fact_checker"
    )

    workflow.add_edge(
    "fact_checker",
    "human_approval"
    )

    workflow.add_conditional_edges(
    "human_approval",
    approval_router
    )

    app = workflow.compile()

    return app


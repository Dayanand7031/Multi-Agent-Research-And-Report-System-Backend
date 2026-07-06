
# app/agents/human_approval.py

from app.schemas.state import AppState


def human_approval_agent(state: AppState):
    """
    Human approval is handled by the UI (Streamlit).

    The UI sets:
        state["approved"]
        state["feedback"]
    """

    state["approved"] = state.get(
        "approved",
        True
    )

    state["feedback"] = state.get(
        "feedback",
        ""
    )

    return state


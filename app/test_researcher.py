from agents.researcher import researcher_agent

state = {
    "topic": "Artificial Intelligence in Healthcare",
    "subtasks": [
        "Current applications of AI in healthcare",
        "Market size and growth trends"
    ],
    "research_data": {},
    "insights": {},
    "draft_report": "",
    "fact_checked_report": "",
    "approved": False
}

state = researcher_agent(state)

from pprint import pprint
pprint(state["research_data"])
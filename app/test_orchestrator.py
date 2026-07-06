from agents.orchestrator import orchestrator_agent

state = {
    "topic": "Artificial Intelligence in Healthcare",
    "subtasks": [],
    "research_data": {},
    "insights": {},
    "draft_report": "",
    "fact_checked_report": "",
    "approved": False
}

result = orchestrator_agent(state)

print(result["subtasks"])
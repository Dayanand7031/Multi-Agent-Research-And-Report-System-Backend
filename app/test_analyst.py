from agents.analyst import analyst_agent

state = {
    "topic": "Artificial Intelligence in Healthcare",
    "subtasks": [],
    "research_data": {
        "Market Size": [
            {
                "title": "McKinsey",
                "url": "https://example.com",
                "content": "The global AI healthcare market is expected to reach..."
            }
        ]
    },
    "insights": {},
    "draft_report": "",
    "fact_checked_report": "",
    "approved": False
}

state = analyst_agent(state)

print(state["insights"])
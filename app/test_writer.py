from agents.writer import writer_agent

state = {
    "topic": "Artificial Intelligence in Healthcare",
    "subtasks": [],
    "research_data": {},
    "insights": {
        "Market Size": {
            "summary": "The market is growing rapidly.",
            "key_points": [
                "Increasing AI adoption",
                "More investments"
            ],
            "statistics": [
                "$10B by 2025"
            ],
            "major_findings": [
                "North America dominates"
            ],
            "sources": [
                "https://example.com"
            ]
        }
    },
    "draft_report": "",
    "fact_checked_report": "",
    "references": [],
    "approved": False
}

state = writer_agent(state)

print(state["draft_report"])
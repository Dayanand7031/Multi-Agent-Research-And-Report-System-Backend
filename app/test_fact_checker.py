
from agents.fact_checker import fact_checker_agent

state = {
    "topic": "Artificial Intelligence in Healthcare",
    "subtasks": [],
    "research_data": {
        "Market Size": [
            {
                "title": "Market Report",
                "url": "https://example.com",
                "content": """
                The AI healthcare market is expected
                to reach $10B by 2025.
                North America currently dominates
                the market.
                """
            }
        ]
    },
    "insights": {
        "Market Size": {
            "summary": "The market is growing rapidly.",
            "key_points": [
                "Increasing AI adoption"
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
    "draft_report": "# Artificial Intelligence in Healthcare\n",
    "fact_checked_report": "",
    "fact_check_results": {},
    "references": [],
    "approved": False
}

state = fact_checker_agent(state)

print(state["fact_check_results"])
print()
print(state["fact_checked_report"])
print(state["report_metadata"])

from typing import TypedDict

class AppState(TypedDict):
    topic: str
    subtasks: list
    research_data: dict
    insights: dict
    draft_report: str
    fact_checked_report: str
    fact_check_results: dict
    references: list
    report_metadata: dict
    feedback: str
    approved: bool
import time
import uuid

from graph.workflow import build_workflow

app = build_workflow()

initial_state = {
    "topic": "Artificial Intelligence in Healthcare",
    "subtasks": [],
    "research_data": {},
    "insights": {},
    "draft_report": "",
    "fact_checked_report": "",
    "fact_check_results": {},
    "references": [],
    "report_metadata": {},
    "approved": False,
    "feedback": "",
}

start = time.time()

result = app.invoke(initial_state)

execution_time = round(
    time.time() - start,
    2
)

result["report_metadata"]["execution_time"] = (
    execution_time
)

result["report_metadata"]["sources"] = len(
    result["references"]
)



print(result["report_metadata"])
print()
print(result["fact_checked_report"])


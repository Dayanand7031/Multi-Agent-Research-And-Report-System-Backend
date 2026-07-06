
# app/agents/researcher.py

from concurrent.futures import ThreadPoolExecutor
from app.tools.tavily_search import search_web
from app.schemas.state import AppState



from concurrent.futures import ThreadPoolExecutor, as_completed


def researcher_agent(state: AppState):
    research_data = {}

    with ThreadPoolExecutor(max_workers=5) as executor:
        future_to_task = {
            executor.submit(search_web, task): task
            for task in state["subtasks"]
        }

        for future in as_completed(future_to_task):
            task = future_to_task[future]

            try:
                research_data[task] = future.result()
            except Exception as e:
                print(f"Error researching '{task}': {e}")
                research_data[task] = []

    state["research_data"] = research_data
    return state


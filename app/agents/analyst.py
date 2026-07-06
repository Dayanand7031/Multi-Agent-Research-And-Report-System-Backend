
# app/agents/analyst.py

import json
from app.schemas.state import AppState
from app.llms.groq_llm import llm


def analyst_agent(state: AppState):
    """
    Analyze research data and generate structured insights.
    """

    insights = {}

    for task, documents in state["research_data"].items():

        combined_content = ""

        for doc in documents:
            content = doc.get("content", "")
            combined_content += content + "\n\n"

        if not combined_content.strip():
            insights[task] = {
                "summary": "No information found.",
                "key_points": [],
                "statistics": [],
                "sources": []
            }
            continue

        prompt = f"""
You are a senior research analyst.

Research Topic:
{task}

Research Content:
{combined_content[:12000]}

Extract:

    1. A short summary
    2. Key points
    3. Important statistics or numbers
    4. Major findings

    For statistics, extract ONLY meaningful quantitative statistics such as:
    - percentages 
    - counts 
    - money values 
    - years with context 
    - market sizes 
    - patient counts 
    
    Ignore: 
    - page numbers 
    - references 
    - citations 
    - DOI numbers 
    - issue numbers 
    - ISBN numbers 
    - journal volume and issue numbers 
    - page ranges such as 11207-11226 
    - standalone years without context

    Return ONLY valid JSON.

    Example:

{{
    "summary": "...",
    "key_points": [
        "...",
        "..."
    ],
    "statistics": [
        "...",
        "..."
    ],
    "major_findings": [
        "...",
        "..."
    ]
}}
"""

        try:
            response = llm.invoke(prompt)

            content = response.content.strip()

            if content.startswith("```"):
                content = content.replace("```json", "")
                content = content.replace("```", "")
                content = content.strip()

            print(content)

            result = json.loads(content)

        except Exception as e:
            print(f"Analyst error for '{task}': {e}")

            result = {
                "summary": "Analysis failed.",
                "key_points": [],
                "statistics": [],
                "major_findings": []
            }


        result["sources"] = [
            doc.get("url")
            for doc in documents
            if doc.get("url")
        ]

        insights[task] = result

    state["insights"] = insights

    return state


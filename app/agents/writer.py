
# app/agents/writer.py


from app.schemas.state import AppState


def writer_agent(state: AppState):
    """
    Generate a professional research report from the
    structured insights.
    """

    topic = state.get("topic", "")
    insights = state.get("insights", {})
    feedback = state.get(
    "feedback",
    ""
)

    report = f"# {topic}\n\n"

    references = []

    # Executive Summary
    report += "## Executive Summary\n\n"

    summaries = [
        data.get("summary", "")
        for data in insights.values()
        if data.get("summary")
    ]

    report += (
        f"This report presents an analysis of {topic}. "
        "The findings below summarize the key developments, trends, "
        "and insights gathered from multiple sources.\n\n"
    )

    if summaries:
        report += "\n".join(summaries[:3])
    else:
        report += "No summary available."

    report += "\n\n"

    # Reviewer Feedback (if report was rejected)
    if feedback:
        report += "## Reviewer Feedback\n\n"
        report += f"{feedback}\n\n"

    # Detailed Sections
    for section, data in insights.items():

        report += f"## {section}\n\n"

        summary = data.get("summary", "")
        if summary:
            report += f"{summary}\n\n"

        key_points = data.get("key_points", [])
        if key_points:
            report += "### Key Points\n"
            for point in key_points:
                report += f"- {point}\n"
            report += "\n"

        statistics = data.get("statistics", [])
        if statistics:
            report += "### Statistics\n"
            for stat in statistics:
                report += f"- {stat}\n"
            report += "\n"

        findings = data.get("major_findings", [])
        if findings:
            report += "### Major Findings\n"
            for finding in findings:
                report += f"- {finding}\n"
            report += "\n"

        references.extend(
            data.get("sources", [])
        )

    # Conclusion
    report += "## Conclusion\n\n"

    report += (
        f"The research indicates that {topic} is evolving rapidly. "
        "The identified trends, market developments, challenges, and "
        "emerging opportunities suggest that this area will continue "
        "to have significant impact in the coming years. "
        "Further research and continuous monitoring are recommended.\n\n"
    )

    # References
    unique_references = sorted(set(references))

    if unique_references:
        report += "## References\n\n"

        for url in unique_references:
            report += f"- {url}\n"

    state["draft_report"] = report
    state["references"] = unique_references

    return state







# # app/agents/writer.py

# from schemas.state import AppState


# def writer_agent(state: AppState):
#     """
#     Generate a professional research report from the
#     structured insights without using an LLM.
#     """

#     topic = state["topic"]
#     insights = state["insights"]
#     feedback = state["feedback"]

#     report = f"# {topic}\n\n"

#     references = []

#     # Executive Summary
#     report += "## Executive Summary\n\n"

#     summaries = [
#         data.get("summary", "")
#         for data in insights.values()
#         if data.get("summary")
#     ]

#     if summaries:
#         report += (
#         f"This report presents an analysis of {topic}. "
#         "The findings below summarize the key developments, trends, "
#         "and insights gathered from multiple sources.\n\n"
#             )

#         report += "\n".join(summaries[:3])
#     else:
#         report += "No summary available."

#     report += "\n\n"


#     # Reviewer Feedback (if report was rejected) 
#     if feedback: 
#         report += "## Reviewer Feedback\n\n" 
#         report += f"{feedback}\n\n"

#     # Detailed Sections
#     for section, data in insights.items():
#         report += f"## {section}\n\n"

#         summary = data.get("summary", "")
#         if summary:
#             report += f"{summary}\n\n"

#         key_points = data.get("key_points", [])
#         if key_points:
#             report += "### Key Points\n"
#             for point in key_points:
#                 report += f"- {point}\n"
#             report += "\n"

#         statistics = data.get("statistics", [])
#         if statistics:
#             report += "### Statistics\n"
#             for stat in statistics:
#                 report += f"- {stat}\n"
#             report += "\n"

#         findings = data.get("major_findings", [])
#         if findings:
#             report += "### Major Findings\n"
#             for finding in findings:
#                 report += f"- {finding}\n"
#             report += "\n"

#         references.extend(
#             data.get("sources", [])
#         )

#     # Conclusion
#     report += "## Conclusion\n\n"

#     report += (
#     f"The research indicates that {topic} is evolving rapidly. "
#     "The identified trends, market developments, challenges, and "
#     "emerging opportunities suggest that this area will continue "
#     "to have significant impact in the coming years. Further "
#     "research and continuous monitoring are recommended.\n\n"
#     )

#     # References
#     unique_references = sorted(set(references))

#     if unique_references:
#         report += "## References\n\n"

#         for url in unique_references:
#             report += f"- {url}\n"

#     state["draft_report"] = report
#     state["references"] = unique_references

#     return state


# app/agents/fact_checker.py

import json
import uuid

from app.schemas.state import AppState
from app.llms.groq_llm import llm


def fact_checker_agent(state: AppState):
    """
    Verify insights against the original research data.
    More reliable than one giant batch call.
    """

    fact_check_results = {}

    # ---------------------------------------------------
    # Fact Check Each Section Separately
    # ---------------------------------------------------
    for section, insights in state["insights"].items():

        documents = state["research_data"].get(
            section,
            []
        )

        source_text = "\n\n".join(
            doc.get("content", "")
            for doc in documents
        )

        claims = []

        claims.extend(
            insights.get("key_points", [])
        )

        claims.extend(
            insights.get("statistics", [])
        )

        claims.extend(
            insights.get("major_findings", [])
        )

        if not claims:
            continue

        prompt = f"""
You are a fact-checking assistant.

Source Material:
{source_text[:1500]}

Claims:
{json.dumps(claims, indent=2)}

For each claim determine:

- VERIFIED
- UNVERIFIED
- CONTRADICTED

Return ONLY valid JSON.

Example:

[
  {{
      "claim": "The market is worth $10B",
      "status": "VERIFIED",
      "reason": "The source explicitly states this."
  }}
]
"""

        try:
            response = llm.invoke(prompt)

            content = response.content.strip()

            if content.startswith("```"):
                content = (
                    content
                    .replace("```json", "")
                    .replace("```", "")
                    .strip()
                )

            print(
                f"\n===== FACT CHECK RESPONSE ({section}) ====="
            )
            print(content)

            results = json.loads(content)

        except json.JSONDecodeError as e:
            print(
                f"JSON error in {section}: {e}"
            )

            print(
                "Last 1000 chars:"
            )
            print(content[-1000:])

            results = []

        except Exception as e:
            print(
                f"Fact checking error in {section}: {e}"
            )
            results = []

        fact_check_results[section] = results

    # ---------------------------------------------------
    # Save Results
    # ---------------------------------------------------
    state["fact_check_results"] = (
        fact_check_results
    )

    # ---------------------------------------------------
    # Build Report
    # ---------------------------------------------------
    report = state["draft_report"]

    report += "\n\n## Fact Check Summary\n\n"

    verified = 0
    unverified = 0
    contradicted = 0

    for section, checks in fact_check_results.items():

        report += f"### {section}\n\n"

        for item in checks:

            status = item.get(
                "status",
                "UNVERIFIED"
            )

            claim = item.get(
                "claim",
                "Unknown claim"
            )

            reason = item.get(
                "reason",
                ""
            )

            if status == "VERIFIED":
                icon = "✔"
                verified += 1

            elif status == "CONTRADICTED":
                icon = "❌"
                contradicted += 1

            else:
                icon = "⚠"
                unverified += 1

            report += (
                f"{icon} {claim}\n"
                f"    Status: {status}\n"
                f"    Reason: {reason}\n\n"
            )

    # ---------------------------------------------------
    # Statistics
    # ---------------------------------------------------
    total = (
        verified +
        unverified +
        contradicted
    )

    weighted_score = (
        verified
        + 0.5 * unverified
        + 0 * contradicted
    )

    confidence = (
        round(
            (weighted_score / total) * 100,
            2
        )
        if total > 0
        else 0
    )

    if confidence >= 90:
        quality = "HIGH"
    elif confidence >= 75:
        quality = "MEDIUM"
    elif confidence == 0 and total == 0:
        quality = "NOT_CHECKED"
    else:
        quality = "LOW"

    total_sections = len(
        state["insights"]
    )

    checked_sections = len(
        [
            s
            for s in fact_check_results.values()
            if s
        ]
    )

    coverage = (
        round(
            (checked_sections / total_sections) * 100,
            2
        )
        if total_sections > 0
        else 0
    )

    report += (
        f"\n### Fact Check Statistics\n\n"
        f"✔ Verified: {verified}\n\n"
        f"⚠ Unverified: {unverified}\n\n"
        f"❌ Contradicted: {contradicted}\n\n"
        f"🎯 Confidence Score: {confidence}%\n\n"
        f"📊 Coverage: {coverage}%\n"
        f"📈 Quality: {quality}\n"
    )

    # ---------------------------------------------------
    # Metadata
    # ---------------------------------------------------
    state["report_metadata"] = {
        "report_id": str(uuid.uuid4()),
        "verified": verified,
        "unverified": unverified,
        "contradicted": contradicted,
        "confidence": confidence,
        "coverage": coverage,
        "quality": quality,
    }

    state["fact_checked_report"] = report

    return state


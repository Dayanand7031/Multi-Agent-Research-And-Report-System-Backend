
import time

from fastapi import APIRouter,HTTPException

from app.graph.workflow import build_workflow
from app.schemas.api import (
    ResearchRequest,
    ResearchResponse,
)


from fastapi.responses import FileResponse
from app.db.database import SessionLocal
from app.models.report import ResearchReport
from app.utils.pdf_generator import create_pdf
from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.repositories.report_repo import (
    create_report,  
    get_report_pdf
)

router = APIRouter(tags=["Research"], prefix="/research")

workflow = build_workflow()


@router.post(
    "",
    response_model=ResearchResponse
)
def generate_report(
    request: ResearchRequest,
    db: Session = Depends(get_db)
):
    initial_state = {
        "topic": request.topic,
        "subtasks": [],
        "research_data": {},
        "insights": {},
        "draft_report": "",
        "fact_checked_report": "",
        "fact_check_results": {},
        "references": [],
        "report_metadata": {},
        "approved": True,
        "feedback": request.feedback
    }

    start = time.time()

    result = workflow.invoke(
        initial_state
    )

    create_report(
    db=db,
    topic=request.topic,
    report=result["fact_checked_report"],
    metadata=result["report_metadata"]
    )

    execution_time = round(
        time.time() - start,
        2
    )

    result["report_metadata"][
        "execution_time"
    ] = execution_time

    result["report_metadata"][
        "sources"
    ] = len(
        result["references"]
    )

    return {
        "report":
            result["fact_checked_report"],
        "metadata":
            result["report_metadata"]
    }


@router.get("/reports/{report_id}/pdf")
def download_pdf(
    report_id: str,
    db: Session = Depends(get_db)
):
    pdf_path, filename = get_report_pdf(
        db=db,
        report_id=report_id
    )

    return FileResponse(
        path=pdf_path,
        media_type="application/pdf",
        filename=filename
    )
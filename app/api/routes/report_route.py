from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.repositories.report_repo import approve_report

from app.repositories.report_repo import (
    get_all_reports,
    get_report_by_report_id,
    delete_report
)

router = APIRouter(
    prefix="/research/reports",
    tags=["Reports"]
)



# @router.get("/")
# def fetch_all_reports(
#     db: Session = Depends(get_db)
# ):

#     reports = get_all_reports(db)

#     return [
#         {
#             "report_id": report.report_id,
#             "topic": report.topic,
#             "approved": report.approved,
#             "created_at": report.created_at,
#             "quality": report.report_metadata.get(
#                 "quality"
#             ),
#         }
#         for report in reports
#     ]

@router.get("/")
def fetch_all_reports(
    db: Session = Depends(get_db)
):
    try:

        reports = get_all_reports(db)

        return [
            {
                "report_id": report.report_id,
                "topic": report.topic,
                "approved": report.approved,
                "created_at": report.created_at,
                "quality": report.report_metadata.get("quality"),
            }
            for report in reports
        ]

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


@router.patch("/{report_id}/approve")
def approve_report_api(
    report_id: str,
    db: Session = Depends(get_db)
):

    report = approve_report(
        db,
        report_id
    )

    if report is None:
        raise HTTPException(
            status_code=404,
            detail="Report not found."
        )

    return {
        "message": "Report approved successfully."
    }



@router.get("/{report_id}")
def fetch_report(
    report_id: str,
    db: Session = Depends(get_db)
):

    report = get_report_by_report_id(
        db,
        report_id
    )

    if report is None:
        raise HTTPException(
            status_code=404,
            detail="Report not found."
        )

    return {
        "report_id": report.report_id,
        "topic": report.topic,
        "report": report.report,
        "metadata": report.report_metadata,
        "approved": report.approved,
        "created_at": report.created_at,
    }



@router.delete("/{report_id}")
def remove_report(
    report_id: str,
    db: Session = Depends(get_db)
):

    report = delete_report(
        db,
        report_id
    )

    if report is None:
        raise HTTPException(
            status_code=404,
            detail="Report not found."
        )

    return {
        "message": "Report deleted successfully."
    }





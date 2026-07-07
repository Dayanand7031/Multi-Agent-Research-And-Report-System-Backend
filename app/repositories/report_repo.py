from app.models.report import ResearchReport
from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.utils.pdf_generator import create_pdf

def create_report(
    db: Session,
    topic: str,
    report: str,
    metadata: dict,
    approved=False
):
    db_report = ResearchReport(
    report_id=metadata["report_id"],
    topic=topic,
    report=report,
    report_metadata=metadata,
    approved=approved
    )

    db.add(db_report)
    db.commit()
    db.refresh(db_report)

    return db_report




def get_all_reports(db):
    """
    Fetch all reports ordered by latest first.
    """
    return (
        db.query(ResearchReport)
        .order_by(ResearchReport.created_at.desc())
        .all()
    )


def get_report_by_report_id(
    db,
    report_id: str
):
    """
    Fetch a single report using report_id.
    """
    return (
        db.query(ResearchReport)
        .filter(
            ResearchReport.report_id == report_id
        )
        .first()
    )


def delete_report(
    db,
    report_id: str
):
    """
    Delete a report using report_id.
    """

    report = (
        db.query(ResearchReport)
        .filter(
            ResearchReport.report_id == report_id
        )
        .first()
    )

    if report is None:
        return None

    db.delete(report)
    db.commit()

    return report


# def approve_report(db, report_id: str):

#     report = (
#         db.query(ResearchReport)
#         .filter(
#             ResearchReport.report_id == report_id
#         )
#         .first()
#     )

#     if report is None:
#         return None

#     report.approved = True

#     db.commit()
#     db.refresh(report)

#     return report

def approve_report(db, report_id: str):

    report = (
        db.query(ResearchReport)
        .filter(
            ResearchReport.report_id == report_id
        )
        .first()
    )

    if report is None:
        return None

    # Mark approved
    report.approved = True

    # Generate PDF
    pdf_path = create_pdf(
        report.report,
        report.report_id
    )

    # Save path
    report.pdf_path = pdf_path

    db.commit()
    db.refresh(report)

    return report


def get_report_pdf(
    db,
    report_id: str
):
    report = (
        db.query(ResearchReport)
        .filter(
            ResearchReport.report_id == report_id
        )
        .first()
    )

    if not report:
        raise HTTPException(
            status_code=404,
            detail="Report not found."
        )

    if not report.approved:
        raise HTTPException(
            status_code=400,
            detail="Report has not been approved yet."
        )

    if not report.pdf_path:
        raise HTTPException(
            status_code=404,
            detail="PDF has not been generated."
        )

    return (
        report.pdf_path,
        f"{report.topic}.pdf"
    )
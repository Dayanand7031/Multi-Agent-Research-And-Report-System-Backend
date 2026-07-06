from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Boolean,
    DateTime,
    JSON
)

from datetime import datetime

from app.db.database import Base


class ResearchReport(Base):
    __tablename__ = "research_reports"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    report_id = Column(
        String,
        unique=True,
        nullable=False
    )

    topic = Column(
        String,
        nullable=False
    )

    report = Column(
        Text,
        nullable=False
    )

    report_metadata = Column(
        JSON,
        nullable=False
        )

    approved = Column(
        Boolean,
        default=False
    )

    pdf_path = Column(
    Text,
    nullable=True
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )


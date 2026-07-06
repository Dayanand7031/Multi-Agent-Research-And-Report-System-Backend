import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app.db.database import engine
from app.models.report import ResearchReport
from app.db.database import Base

Base.metadata.create_all(
    bind=engine
)

print("Tables created.")



from pydantic import BaseModel


class ResearchRequest(BaseModel):
    topic: str
    feedback: str = ""


class ResearchResponse(BaseModel):
    report: str
    metadata: dict

from typing import List

from pydantic import BaseModel, Field


class JobFitResult(BaseModel):
    fit_score: float = Field(ge=0, le=10)
    company: str
    role: str
    summary: str
    strengths: List[str]
    concerns: List[str]
    missing_keywords: List[str]


class CoverLetterResult(BaseModel):
    company: str
    role: str
    letter: str

"""
Pydantic models shared across the API, scorer, and extractor.
"""

from typing import List, Optional
from pydantic import BaseModel, Field


class Education(BaseModel):
    degree: Optional[str] = None
    field: Optional[str] = None
    institution: Optional[str] = None
    raw_text: Optional[str] = None


class Experience(BaseModel):
    title: Optional[str] = None
    company: Optional[str] = None
    duration_years: Optional[float] = None
    raw_text: Optional[str] = None


class CandidateProfile(BaseModel):
    """Structured data extracted from a single resume."""
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    skills: List[str] = Field(default_factory=list)
    education: List[Education] = Field(default_factory=list)
    experience: List[Experience] = Field(default_factory=list)
    total_experience_years: float = 0.0
    raw_text: str = ""


class JobDescription(BaseModel):
    title: str
    description: str
    required_skills: List[str] = Field(default_factory=list)
    min_experience_years: float = 0.0
    required_education_level: Optional[str] = None  # e.g. "bachelor", "master"


class ScoreBreakdown(BaseModel):
    semantic_similarity: float
    skills_match: float
    experience_match: float
    education_match: float
    final_score: float


class MatchedSkills(BaseModel):
    matched: List[str] = Field(default_factory=list)
    missing: List[str] = Field(default_factory=list)


class CandidateResult(BaseModel):
    filename: str
    candidate: CandidateProfile
    scores: ScoreBreakdown
    skill_gap: MatchedSkills


class RankingResponse(BaseModel):
    job_title: str
    total_candidates: int
    results: List[CandidateResult]

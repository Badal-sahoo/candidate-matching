from pydantic import BaseModel
from typing import List, Dict
from .candidate import Candidate
from .job import Job


# -------- Request --------
class MatchRequest(BaseModel):
    candidate: Candidate


# -------- Response --------
class ScoreBreakdown(BaseModel):
    skill_match: float
    location_match: float
    salary_match: float
    experience_match: float
    role_match: float


class MatchResult(BaseModel):
    job_id: str
    match_score: float
    breakdown: ScoreBreakdown
    missing_skills: List[str]
    recommendation_reason: str


class MatchResponse(BaseModel):
    matches: List[MatchResult]

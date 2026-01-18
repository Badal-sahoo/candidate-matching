from pydantic import BaseModel
from typing import List


class Education(BaseModel):
    degree: str
    field: str
    cgpa: float


class Candidate(BaseModel):
    skills: List[str]
    experience_years: int
    preferred_locations: List[str]
    preferred_roles: List[str]
    expected_salary: int
    education: Education

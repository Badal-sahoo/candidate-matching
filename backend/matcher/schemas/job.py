from pydantic import BaseModel
from typing import List, Tuple


class Job(BaseModel):
    job_id: str
    title: str
    required_skills: List[str]
    experience_required: str
    location: str
    salary_range: Tuple[int, int]
    company: str

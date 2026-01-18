from typing import List, Tuple
import re
from rapidfuzz import fuzz



def calculate_skill_match(
    candidate_skills: List[str],
    required_skills: List[str],
    threshold: int = 80
) -> Tuple[float, List[str]]:
    """
    Fuzzy skill matching using rapidfuzz
    """

    matched = set()
    missing = []

    candidate_lower = [s.lower() for s in candidate_skills]

    for req in required_skills:
        req_lower = req.lower()
        found = False

        for cand in candidate_lower:
            score = fuzz.ratio(req_lower, cand)
            if score >= threshold:
                matched.add(req_lower)
                found = True
                break

        if not found:
            missing.append(req_lower)

    if not required_skills:
        return 0.0, []

    skill_score = (len(matched) / len(required_skills)) * 100
    return round(skill_score, 2), missing




def calculate_location_match(
    preferred_locations: List[str],
    job_location: str
) -> float:
    """
    Returns:
    - location_match_score (0 or 100)
    """

    preferred = [loc.lower() for loc in preferred_locations]
    job_loc = job_location.lower()

    if job_loc in preferred:
        return 100.0

    return 0.0

def calculate_salary_match(
    expected_salary: int,
    salary_range: tuple[int, int]
) -> float:
    """
    Returns:
    - salary_match_score (0–100)
    """

    min_salary, max_salary = salary_range

    # Perfect fit
    if min_salary <= expected_salary <= max_salary:
        return 100.0

    # Slightly above max (within 10%)
    if expected_salary <= max_salary * 1.1:
        return 70.0

    # Slightly below min (within 10%)
    if expected_salary >= min_salary * 0.9:
        return 70.0

    return 0.0




def calculate_experience_match(
    candidate_experience: int,
    experience_required: str
) -> float:
    """
    Returns:
    - experience_match_score (0–100)
    """

    # Extract numbers from string like "0-2 years"
    match = re.findall(r"\d+", experience_required)

    if len(match) != 2:
        return 0.0

    min_exp, max_exp = map(int, match)

    # Perfect fit
    if min_exp <= candidate_experience <= max_exp:
        return 100.0

    # Slightly underqualified (within 1 year)
    if candidate_experience + 1 == min_exp:
        return 70.0

    # Slightly overqualified (within 1 year)
    if candidate_experience - 1 == max_exp:
        return 70.0

    return 0.0



from typing import List
from rapidfuzz import fuzz


def calculate_role_match(
    preferred_roles: List[str],
    job_title: str,
    threshold: int = 70
) -> float:
    """
    Fuzzy role matching using token-based similarity
    """

    job = job_title.lower()

    for role in preferred_roles:
        role_lower = role.lower()

        score = fuzz.token_set_ratio(job, role_lower)

        if score >= threshold:
            return 100.0

    return 0.0



def calculate_final_score(
    skill_score: float,
    location_score: float,
    salary_score: float,
    experience_score: float,
    role_score: float
) -> float:
    """
    Weighted final score (0–100)
    """

    weights = {
        "skill": 0.40,
        "location": 0.20,
        "salary": 0.15,
        "experience": 0.15,
        "role": 0.10,
    }

    final_score = (
        skill_score * weights["skill"]
        + location_score * weights["location"]
        + salary_score * weights["salary"]
        + experience_score * weights["experience"]
        + role_score * weights["role"]
    )

    return round(final_score, 2)

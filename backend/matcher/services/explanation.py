def generate_explanation(
    job_id: str,
    breakdown,
    missing_skills
):
    explanations = []

    # Skill explanation
    if missing_skills:
        explanations.append(
            f"You are missing {', '.join(missing_skills)}, which reduced your skill score."
        )
    else:
        explanations.append("You meet all required skills for this job.")

    # Location
    if breakdown.location_match == 100:
        explanations.append("The job location matches your preference.")

    # Salary
    if breakdown.salary_match == 100:
        explanations.append("Your expected salary fits within the offered range.")

    # Experience
    if breakdown.experience_match == 100:
        explanations.append("Your experience level matches the job requirement.")

    # Role
    if breakdown.role_match == 100:
        explanations.append("Your preferred role aligns with this job title.")

    return {
        "job_id": job_id,
        "summary": " ".join(explanations),
        "improvement_tips": missing_skills
    }

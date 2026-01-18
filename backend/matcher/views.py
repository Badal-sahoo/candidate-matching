from django.shortcuts import render
import json
import os
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from pydantic import ValidationError
from .schemas.match import MatchRequest, MatchResult, ScoreBreakdown
from .services.scoring import (
    calculate_skill_match,
    calculate_location_match,
    calculate_salary_match,
    calculate_experience_match,
    calculate_role_match,
    calculate_final_score,
)
from .utils.pagination import paginate
from django.core.cache import cache
from .cache.cache_keys import generate_match_cache_key
from .services.explanation import generate_explanation

# Helper to load jobs from JSON
def get_jobs_from_json():
    json_path = os.path.join(settings.BASE_DIR, 'jobs.json')
    try:
        with open(json_path, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []

# Helper to save jobs to JSON
def save_jobs_to_json(jobs_data):
    json_path = os.path.join(settings.BASE_DIR, 'jobs.json')
    with open(json_path, 'w') as f:
        json.dump(jobs_data, f, indent=4)

def health(request):
    return JsonResponse({"status": "backend running"})

@csrf_exempt
def match_jobs(request):
    if request.method != "POST":
        return JsonResponse({"error": "Only POST method allowed"}, status=405)

    try:
        data = json.loads(request.body)
        page = int(request.GET.get("page", 1))
        page_size = int(request.GET.get("page_size", 10))

        # Check cache
        cache_key = generate_match_cache_key(data, page, page_size)
        cached_response = cache.get(cache_key)
        if cached_response:
            return JsonResponse(cached_response, safe=False)

    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    try:
        payload = MatchRequest.model_validate(data)
    except ValidationError as e:
        return JsonResponse({"error": e.errors()}, status=400)

    candidate = payload.candidate

    # 🔥 FETCH JOBS FROM JSON FILE INSTEAD OF DB
    jobs_data = get_jobs_from_json()
    results = []

    for job in jobs_data:
        # Note: Accessing dict keys instead of model attributes
        skill_score, missing_skills = calculate_skill_match(
            candidate.skills,
            job["required_skills"]
        )

        location_score = calculate_location_match(
            candidate.preferred_locations,
            job["location"]
        )

        salary_score = calculate_salary_match(
            candidate.expected_salary,
            (job["salary_min"], job["salary_max"])
        )

        experience_score = calculate_experience_match(
            candidate.experience_years,
            job["experience_required"]
        )

        role_score = calculate_role_match(
            candidate.preferred_roles,
            job["title"]
        )

        final_score = calculate_final_score(
            skill_score,
            location_score,
            salary_score,
            experience_score,
            role_score
        )

        breakdown = ScoreBreakdown(
            skill_match=skill_score,
            location_match=location_score,
            salary_match=salary_score,
            experience_match=experience_score,
            role_match=role_score,
        )

        result = MatchResult(
            job_id=job["job_id"],
            match_score=final_score,
            breakdown=breakdown,
            missing_skills=missing_skills,
            recommendation_reason=f"Matched {len(job['required_skills']) - len(missing_skills)}/{len(job['required_skills'])} required skills"
        )

        results.append(result)

    # Sort by score
    results.sort(key=lambda x: x.match_score, reverse=True)

    # Pagination
    paginated_results, total_pages = paginate(results, page, page_size)

    response = {
        "page": page,
        "page_size": page_size,
        "total_pages": total_pages,
        "total_matches": len(results),
        "matches": [r.model_dump() for r in paginated_results],
    }

    cache.set(cache_key, response, timeout=300)
    return JsonResponse(response, safe=False)


@csrf_exempt
def explain_match(request):
    if request.method != "POST":
        return JsonResponse({"error": "Only POST allowed"}, status=405)

    try:
        data = json.loads(request.body)
        job_id = data["job_id"]
        breakdown = data["breakdown"]
        missing_skills = data.get("missing_skills", [])
    except (json.JSONDecodeError, KeyError):
        return JsonResponse({"error": "Invalid request"}, status=400)

    explanation = generate_explanation(
        job_id=job_id,
        breakdown=type("obj", (), breakdown),
        missing_skills=missing_skills
    )

    return JsonResponse(explanation, safe=False)

@csrf_exempt
def create_job(request):
    if request.method != "POST":
        return JsonResponse({"error": "Only POST allowed"}, status=405)

    try:
        data = json.loads(request.body)
        jobs = get_jobs_from_json()

        # Check duplicate ID
        if any(j["job_id"] == data["job_id"] for j in jobs):
             return JsonResponse(
                {"error": "Job with this job_id already exists", "code": "DUPLICATE_JOB_ID"},
                status=400,
            )

        new_job = {
            "job_id": data["job_id"],
            "title": data["title"],
            "required_skills": data["required_skills"],
            "experience_required": data["experience_required"],
            "location": data["location"],
            "salary_min": data["salary_range"][0],
            "salary_max": data["salary_range"][1],
            "company": data["company"],
        }
        
        jobs.append(new_job)
        save_jobs_to_json(jobs)

    except (json.JSONDecodeError, KeyError, IndexError):
        return JsonResponse({"error": "Invalid Data"}, status=400)

    return JsonResponse({"message": "Job created successfully"}, status=201)

def list_jobs(request):
    jobs = get_jobs_from_json()
    # Transform to expected list format if needed, but JSON structure is already close
    formatted_jobs = []
    for job in jobs:
        formatted_jobs.append({
            "job_id": job["job_id"],
            "title": job["title"],
            "required_skills": job["required_skills"],
            "experience_required": job["experience_required"],
            "location": job["location"],
            "salary_range": [job["salary_min"], job["salary_max"]],
            "company": job["company"],
        })
    return JsonResponse({"jobs": formatted_jobs})

@csrf_exempt
def update_delete_job(request, job_id):
    jobs = get_jobs_from_json()
    job_index = next((i for i, item in enumerate(jobs) if item["job_id"] == job_id), -1)

    if job_index == -1:
        return JsonResponse({"error": "Job not found"}, status=404)

    if request.method == "DELETE":
        jobs.pop(job_index)
        save_jobs_to_json(jobs)
        return JsonResponse({"message": "Job deleted successfully"})

    if request.method == "PUT":
        try:
            data = json.loads(request.body)
            job = jobs[job_index]
            
            # Update fields
            job["title"] = data.get("title", job["title"])
            job["required_skills"] = data.get("required_skills", job["required_skills"])
            job["experience_required"] = data.get("experience_required", job["experience_required"])
            job["location"] = data.get("location", job["location"])
            
            if "salary_range" in data:
                job["salary_min"] = data["salary_range"][0]
                job["salary_max"] = data["salary_range"][1]
                
            job["company"] = data.get("company", job["company"])
            
            jobs[job_index] = job
            save_jobs_to_json(jobs)
            return JsonResponse({"message": "Job updated successfully"})
            
        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON"}, status=400)
            
    return JsonResponse({"error": "Method not allowed"}, status=405)
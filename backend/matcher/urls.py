from django.urls import path
from .views import health
from .views import match_jobs
from .views import match_jobs, explain_match
from .views import (
    match_jobs,
    explain_match,
    create_job,
    list_jobs,
    update_delete_job,
)

urlpatterns = [
    path("health/", health),
    path("match/", match_jobs),
    path("match/", match_jobs),
    path("match/explain/", explain_match),
    path("jobs/", list_jobs),
    path("jobs/create/", create_job),
    path("jobs/<str:job_id>/", update_delete_job),

]





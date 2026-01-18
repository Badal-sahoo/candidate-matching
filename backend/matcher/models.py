from django.db import models


class Job(models.Model):
    job_id = models.CharField(max_length=50, unique=True)
    title = models.CharField(max_length=200)
    required_skills = models.JSONField()
    experience_required = models.CharField(max_length=50)
    location = models.CharField(max_length=100)
    salary_min = models.IntegerField()
    salary_max = models.IntegerField()
    company = models.CharField(max_length=100)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.company})"

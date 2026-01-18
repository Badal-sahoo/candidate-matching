import json
import os

# 20 Sample Jobs Data
jobs_data = [
  {
    "job_id": "JOB-001",
    "title": "Senior Backend Engineer",
    "company": "TechFlow Solutions",
    "required_skills": ["Python", "Django", "PostgreSQL", "Redis"],
    "location": "Remote",
    "experience_required": "5+ years",
    "salary_min": 120000,
    "salary_max": 150000
  },
  {
    "job_id": "JOB-002",
    "title": "Frontend Developer",
    "company": "Creative Pixel",
    "required_skills": ["React", "TypeScript", "Tailwind CSS"],
    "location": "New York, NY",
    "experience_required": "3+ years",
    "salary_min": 90000,
    "salary_max": 115000
  },
  {
    "job_id": "JOB-003",
    "title": "Full Stack Developer",
    "company": "StartUp Inc",
    "required_skills": ["Node.js", "React", "MongoDB", "AWS"],
    "location": "San Francisco, CA",
    "experience_required": "2-4 years",
    "salary_min": 110000,
    "salary_max": 140000
  },
  {
    "job_id": "JOB-004",
    "title": "Data Scientist",
    "company": "DataMinds",
    "required_skills": ["Python", "Pandas", "Scikit-Learn", "SQL"],
    "location": "Remote",
    "experience_required": "4+ years",
    "salary_min": 130000,
    "salary_max": 160000
  },
  {
    "job_id": "JOB-005",
    "title": "DevOps Engineer",
    "company": "CloudSystems",
    "required_skills": ["Docker", "Kubernetes", "AWS", "Terraform"],
    "location": "Austin, TX",
    "experience_required": "3+ years",
    "salary_min": 115000,
    "salary_max": 135000
  },
  {
    "job_id": "JOB-006",
    "title": "Machine Learning Engineer",
    "company": "AI Forward",
    "required_skills": ["PyTorch", "TensorFlow", "Python", "MLOps"],
    "location": "Boston, MA",
    "experience_required": "3+ years",
    "salary_min": 140000,
    "salary_max": 170000
  },
  {
    "job_id": "JOB-007",
    "title": "Product Manager",
    "company": "InnovateX",
    "required_skills": ["Agile", "Jira", "Product Strategy", "Communication"],
    "location": "Chicago, IL",
    "experience_required": "5+ years",
    "salary_min": 125000,
    "salary_max": 155000
  },
  {
    "job_id": "JOB-008",
    "title": "UI/UX Designer",
    "company": "DesignHub",
    "required_skills": ["Figma", "Adobe XD", "Prototyping", "User Research"],
    "location": "Remote",
    "experience_required": "3+ years",
    "salary_min": 85000,
    "salary_max": 110000
  },
  {
    "job_id": "JOB-009",
    "title": "Junior Python Developer",
    "company": "CodeFactory",
    "required_skills": ["Python", "Flask", "SQL"],
    "location": "Denver, CO",
    "experience_required": "1-2 years",
    "salary_min": 70000,
    "salary_max": 90000
  },
  {
    "job_id": "JOB-010",
    "title": "Cybersecurity Analyst",
    "company": "SecureNet",
    "required_skills": ["Network Security", "Linux", "Python", "SIEM"],
    "location": "Washington, DC",
    "experience_required": "4+ years",
    "salary_min": 110000,
    "salary_max": 140000
  },
  {
    "job_id": "JOB-011",
    "title": "Mobile Developer (iOS)",
    "company": "Appify",
    "required_skills": ["Swift", "iOS SDK", "Xcode"],
    "location": "Los Angeles, CA",
    "experience_required": "3+ years",
    "salary_min": 115000,
    "salary_max": 145000
  },
  {
    "job_id": "JOB-012",
    "title": "Mobile Developer (Android)",
    "company": "Appify",
    "required_skills": ["Kotlin", "Android Studio", "Java"],
    "location": "Los Angeles, CA",
    "experience_required": "3+ years",
    "salary_min": 115000,
    "salary_max": 145000
  },
  {
    "job_id": "JOB-013",
    "title": "QA Automation Engineer",
    "company": "QualityFirst",
    "required_skills": ["Selenium", "Python", "Jenkins", "TestRail"],
    "location": "Remote",
    "experience_required": "3+ years",
    "salary_min": 95000,
    "salary_max": 120000
  },
  {
    "job_id": "JOB-014",
    "title": "Cloud Architect",
    "company": "SkyHigh Tech",
    "required_skills": ["AWS", "Azure", "System Design", "Networking"],
    "location": "Seattle, WA",
    "experience_required": "8+ years",
    "salary_min": 160000,
    "salary_max": 200000
  },
  {
    "job_id": "JOB-015",
    "title": "Database Administrator",
    "company": "DataKeepers",
    "required_skills": ["PostgreSQL", "Oracle", "SQL Tuning", "Backup/Recovery"],
    "location": "Atlanta, GA",
    "experience_required": "5+ years",
    "salary_min": 105000,
    "salary_max": 130000
  },
  {
    "job_id": "JOB-016",
    "title": "Game Developer",
    "company": "PlayStudio",
    "required_skills": ["C++", "Unreal Engine", "3D Math"],
    "location": "Montreal, QC",
    "experience_required": "4+ years",
    "salary_min": 90000,
    "salary_max": 120000
  },
  {
    "job_id": "JOB-017",
    "title": "Blockchain Developer",
    "company": "ChainReaction",
    "required_skills": ["Solidity", "Ethereum", "Smart Contracts", "Web3.js"],
    "location": "Remote",
    "experience_required": "2+ years",
    "salary_min": 130000,
    "salary_max": 180000
  },
  {
    "job_id": "JOB-018",
    "title": "Technical Writer",
    "company": "DocuTech",
    "required_skills": ["Technical Writing", "Markdown", "API Documentation"],
    "location": "Remote",
    "experience_required": "3+ years",
    "salary_min": 75000,
    "salary_max": 95000
  },
  {
    "job_id": "JOB-019",
    "title": "Sales Engineer",
    "company": "TechSales Co",
    "required_skills": ["Sales", "Technical Presentations", "CRM", "Communication"],
    "location": "Miami, FL",
    "experience_required": "4+ years",
    "salary_min": 100000,
    "salary_max": 140000
  },
  {
    "job_id": "JOB-020",
    "title": "Intern Software Engineer",
    "company": "FutureTech",
    "required_skills": ["Python", "JavaScript", "Git", "Problem Solving"],
    "location": "Remote",
    "experience_required": "0-1 years",
    "salary_min": 40000,
    "salary_max": 60000
  }
]

file_path = "jobs.json"

try:
    with open(file_path, "w") as f:
        json.dump(jobs_data, f, indent=4)
    print(f"SUCCESS: Created {file_path} with {len(jobs_data)} jobs!")
    print(f"File location: {os.path.abspath(file_path)}")
except Exception as e:
    print(f"ERROR: Could not create file. Reason: {e}")
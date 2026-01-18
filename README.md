🚀 Multi-Factor Job Matching Platform

A full-stack job matching and recommendation system that matches candidates to jobs using weighted multi-factor scoring, fuzzy matching, and explainable recommendations.

Built with Django + PostgreSQL on the backend and React (Vite) on the frontend.

📌 Problem Statement

Traditional job portals rely heavily on keyword matching, which often produces poor results.
This project aims to build a smart job matching engine that evaluates candidates against jobs using multiple weighted factors, providing transparent and explainable match scores.

✨ Key Features
🔹 Job Management (Admin)

Create, edit, and delete jobs

PostgreSQL-backed persistence

Duplicate job_id protection

Bulk data seeding via SQL

🔹 Candidate Matching

Weighted scoring algorithm:

Skills

Location

Salary

Experience

Role

Fuzzy matching for:

Skills

Roles

Ranked job recommendations

🔹 Explainability

Dedicated explanation endpoint

Human-readable reasoning for each match

Transparent score breakdown

🔹 Data Ingestion

Manual candidate input

CSV / Excel upload for candidates

Robust input sanitization

🔹 Performance

Pagination support

Caching for repeated match requests

🔹 Frontend UX

Clean multi-page structure:

Home

Job Management

Candidate Matching

React Router based navigation

Component-level CSS

🧠 Scoring Logic

Each job is evaluated using a weighted scoring model:

Factor	Weight
Skills	40%
Location	20%
Salary	15%
Experience	15%
Role	10%

Final score = weighted sum of all individual factors.

🏗️ Tech Stack
Backend

Django

PostgreSQL

Pydantic (for request validation)

Django REST style APIs

Caching (Django cache framework)

Frontend

React (Vite)

React Router

Fetch API

PapaParse (CSV parsing)

XLSX (Excel parsing)

Database

PostgreSQL

📁 Project Structure
backend/
├── config/
├── matcher/
│   ├── models.py
│   ├── views.py
│   ├── services/
│   │   └── scoring.py
│   └── urls.py
└── manage.py

frontend/
├── src/
│   ├── pages/
│   │   ├── HomePage.jsx
│   │   ├── JobPage.jsx
│   │   └── MatchPage.jsx
│   ├── components/
│   │   ├── JobsList.jsx
│   │   └── CandidateUpload.jsx
│   ├── api/
│   │   └── matchApi.js
│   └── App.jsx

⚙️ Setup Instructions
1️⃣ Backend Setup
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

python manage.py migrate
python manage.py runserver


Backend runs at:

http://127.0.0.1:8000

2️⃣ Frontend Setup
cd frontend
npm install
npm run dev


Frontend runs at:

http://localhost:5173

🔌 API Endpoints
Jobs

GET /api/jobs/ – List jobs

POST /api/jobs/create/ – Create job

PUT /api/jobs/<job_id>/ – Update job

DELETE /api/jobs/<job_id>/ – Delete job

Matching

POST /api/match/ – Match candidate to jobs

POST /api/match/explain/ – Explain match score
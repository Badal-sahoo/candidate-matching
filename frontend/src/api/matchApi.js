export async function healthCheck() {
  const res = await fetch("http://127.0.0.1:8000/api/health/");
  return res.json();
}
export async function fetchMatches(candidate, page = 1, pageSize = 10) {
  const res = await fetch(
    `http://127.0.0.1:8000/api/match/?page=${page}&page_size=${pageSize}`,
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ candidate }),
    }
  );

  return res.json();
}



export async function fetchExplanation(job) {
  const res = await fetch(
    "http://127.0.0.1:8000/api/match/explain/",
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        job_id: job.job_id,
        breakdown: job.breakdown,
        missing_skills: job.missing_skills,
      }),
    }
  );

  return res.json();
}
export async function createJob(job) {
  const res = await fetch("http://127.0.0.1:8000/api/jobs/create/", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(job),
  });

  return res.json();
}
export async function deleteJob(job_id) {
  const res = await fetch(
    `http://127.0.0.1:8000/api/jobs/${job_id}/`,
    { method: "DELETE" }
  );
  return res.json();
}

export async function updateJob(job_id, payload) {
  const res = await fetch(
    `http://127.0.0.1:8000/api/jobs/${job_id}/`,
    {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    }
  );
  return res.json();
}

export async function fetchJobs() {
  const res = await fetch("http://127.0.0.1:8000/api/jobs/");
  return res.json();
}

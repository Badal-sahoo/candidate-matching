import { useState, useEffect } from "react";
import JobsList from "../components/JobsList";
import {
  fetchJobs,
  createJob,
  updateJob,
  deleteJob,
} from "../api/matchApi";
import "./JobPage.css"; // Import the CSS file

function JobPage() {
  const [jobs, setJobs] = useState([]);
  const [jobError, setJobError] = useState("");
  const [isEditing, setIsEditing] = useState(false);
  const [editingJobId, setEditingJobId] = useState(null);

  const [job, setJob] = useState({
    job_id: "",
    title: "",
    required_skills: "",
    experience_required: "",
    location: "",
    salary_min: "",
    salary_max: "",
    company: "",
  });

  useEffect(() => {
    fetchJobs().then((data) => setJobs(data.jobs || []));
  }, []);

  const handleDeleteJob = async (job_id) => {
    await deleteJob(job_id);
    const data = await fetchJobs();
    setJobs(data.jobs || []);
  };

  const handleEditJob = (job) => {
    setJob({
      job_id: job.job_id,
      title: job.title,
      required_skills: job.required_skills.join(", "),
      experience_required: job.experience_required,
      location: job.location,
      salary_min: job.salary_range[0],
      salary_max: job.salary_range[1],
      company: job.company,
    });
    setIsEditing(true);
    setEditingJobId(job.job_id);
  };

  const addJob = async () => {
    setJobError("");
    // Basic validation
    if (!job.title || !job.company) {
      setJobError("Title and Company are required.");
      return;
    }

    const payload = {
      title: job.title,
      required_skills: job.required_skills
        .split(",")
        .map((s) => s.trim())
        .filter(Boolean),
      experience_required: job.experience_required,
      location: job.location,
      salary_range: [Number(job.salary_min), Number(job.salary_max)],
      company: job.company,
    };

    let response;

    if (isEditing && editingJobId) {
      response = await updateJob(editingJobId, payload);
      setIsEditing(false);
      setEditingJobId(null);
    } else {
      response = await createJob({
        job_id: job.job_id,
        ...payload,
      });
    }

    if (response?.error) {
      setJobError(response.error);
      return;
    }

    const data = await fetchJobs();
    setJobs(data.jobs || []);

    setJob({
      job_id: "",
      title: "",
      required_skills: "",
      experience_required: "",
      location: "",
      salary_min: "",
      salary_max: "",
      company: "",
    });
  };

  return (
     <div className="job-page">
  <header className="job-header">
    <h1>Job Management</h1>
    <p>Create, edit and manage job listings</p>
  </header>

  <div className="job-body">
    {/* LEFT PANEL */}
    <aside className="job-form-panel">
      <h2>{isEditing ? "Edit Job" : "Create Job"}</h2>

      <div className="job-form">
        <input placeholder="Job ID" value={job.job_id}
          onChange={(e) => setJob({ ...job, job_id: e.target.value })} />

        <input placeholder="Job Title" value={job.title}
          onChange={(e) => setJob({ ...job, title: e.target.value })} />

        <input placeholder="Company Name" value={job.company}
          onChange={(e) => setJob({ ...job, company: e.target.value })} />

        <input placeholder="Location" value={job.location}
          onChange={(e) => setJob({ ...job, location: e.target.value })} />

        <input placeholder="Experience Required" value={job.experience_required}
          onChange={(e) => setJob({ ...job, experience_required: e.target.value })} />

        <input placeholder="Skills (comma separated)" value={job.required_skills}
          onChange={(e) => setJob({ ...job, required_skills: e.target.value })} />

        <div className="salary-group">
          <input placeholder="Min Salary" value={job.salary_min}
            onChange={(e) => setJob({ ...job, salary_min: e.target.value })} />
          <input placeholder="Max Salary" value={job.salary_max}
            onChange={(e) => setJob({ ...job, salary_max: e.target.value })} />
        </div>

        <button onClick={addJob}>
          {isEditing ? "Update Job" : "Create Job"}
        </button>

        {jobError && <p className="error">{jobError}</p>}
      </div>
    </aside>

    {/* RIGHT PANEL */}
    <main className="job-list-panel">
      <div className="job-list-header">
        <h2>All Jobs</h2>
        <span>{jobs.length} Active</span>
      </div>

      <JobsList
        jobs={jobs}
        onDelete={handleDeleteJob}
        onEdit={handleEditJob}
      />
    </main>
  </div>
</div>


  );
}

export default JobPage;
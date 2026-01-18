import './JobsList.css';
function JobsList({ jobs, onDelete, onEdit }) {
  if (jobs.length === 0) return <p>No jobs added yet.</p>;

  return (
    <div className='jobs-container'>
      <h3>Jobs</h3>
      <ul>
        {jobs.map((job) => (
          <li key={job.job_id}>
            <b>{job.title}</b> ({job.company}) <br />
            Location: {job.location} <br />
            Skills: {job.required_skills.join(", ")} <br />
            Salary: {job.salary_range[0]} - {job.salary_range[1]} <br />

            <button type="button" onClick={() => onEdit(job)}>
              Edit
            </button>

            <button
              type="button"
              onClick={() => onDelete(job.job_id)}
            >
              Delete
            </button>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default JobsList;

import { useState } from "react";
import CandidateUpload from "../components/CandidateUpload";
import {
  fetchMatches,
  fetchExplanation,
} from "../api/matchApi";

import "./MatchPage.css";

function MatchPage() {
  const [candidate, setCandidate] = useState({
    skills: "",
    experience_years: "",
    preferred_locations: "",
    preferred_roles: "",
    expected_salary: "",
    education: {
      degree: "",
      field: "",
      cgpa: "",
    },
  });

  const [matches, setMatches] = useState([]);
  const [explanation, setExplanation] = useState("");

  // ---------- MATCH JOBS ----------
  const matchJobs = async () => {
    const cleanList = (value) =>
      value
        ? value.split(",").map((v) => v.trim()).filter(Boolean)
        : [];

    const candidatePayload = {
      skills: cleanList(candidate.skills),
      experience_years: Number(candidate.experience_years || 0),
      preferred_locations: cleanList(candidate.preferred_locations),
      preferred_roles: cleanList(candidate.preferred_roles),
      expected_salary: Number(candidate.expected_salary || 0),
      education: {
        degree: candidate.education.degree || "",
        field: candidate.education.field || "",
        cgpa: Number(candidate.education.cgpa || 0),
      },
    };

    const data = await fetchMatches(candidatePayload);
    setMatches(data.matches || []);
    setExplanation("");
  };

  // ---------- EXPLAIN ----------
  const explainMatch = async (match) => {
    const data = await fetchExplanation(match);
    setExplanation(data.summary);
  };

  return (
    <div className="match-container">
      <div className="match-form">
        <h1>Candidate Matching</h1>

      {/* CSV / Excel upload */}
      <CandidateUpload setCandidate={setCandidate} />

      <h2>Candidate Details</h2>

      <input
        placeholder="Skills (comma separated)"
        onChange={(e) =>
          setCandidate({ ...candidate, skills: e.target.value })
        }
      />
      <input
        placeholder="Experience years"
        onChange={(e) =>
          setCandidate({ ...candidate, experience_years: e.target.value })
        }
      />
      <input
        placeholder="Preferred locations"
        onChange={(e) =>
          setCandidate({ ...candidate, preferred_locations: e.target.value })
        }
      />
      <input
        placeholder="Preferred roles"
        onChange={(e) =>
          setCandidate({ ...candidate, preferred_roles: e.target.value })
        }
      />
      <input
        placeholder="Expected salary"
        onChange={(e) =>
          setCandidate({ ...candidate, expected_salary: e.target.value })
        }
      />

      <h3>Education</h3>
      <input
        placeholder="Degree"
        onChange={(e) =>
          setCandidate({
            ...candidate,
            education: { ...candidate.education, degree: e.target.value },
          })
        }
      />
      <input
        placeholder="Field"
        onChange={(e) =>
          setCandidate({
            ...candidate,
            education: { ...candidate.education, field: e.target.value },
          })
        }
      />
      <input
        placeholder="CGPA"
        onChange={(e) =>
          setCandidate({
            ...candidate,
            education: { ...candidate.education, cgpa: e.target.value },
          })
        }
      />

      <button type="button" onClick={matchJobs}>
        Match Jobs
      </button>
      </div>

      <div className="match-result">
        <h2>Matches</h2>
      <ul>
        {matches.map((m) => (
          <li key={m.job_id}>
            {m.job_id} — Score: {m.match_score}
            <button type="button" onClick={() => explainMatch(m)}>
              Explain
            </button>
          </li>
        ))}
      </ul>

      {explanation && (
        <>
          <h3>Explanation</h3>
          <p>{explanation}</p>
        </>
      )}
      </div>
    </div>
  );
}

export default MatchPage;

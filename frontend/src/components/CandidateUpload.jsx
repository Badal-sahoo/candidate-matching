import Papa from "papaparse";
import * as XLSX from "xlsx";
import "./CandidateUpload.css";

function CandidateUpload({ setCandidate }) {
    const handleFileUpload = (e) => {
        const file = e.target.files[0];
        if (!file) return;

        const ext = file.name.split(".").pop().toLowerCase();

        if (ext === "csv") {
            Papa.parse(file, {
                header: true,
                skipEmptyLines: true,
                complete: (res) => {
                    if (res.data.length > 0) mapCandidate(res.data[0]);
                },
            });
        }

        if (ext === "xlsx") {
            const reader = new FileReader();
            reader.onload = (evt) => {
                const data = new Uint8Array(evt.target.result);
                const workbook = XLSX.read(data, { type: "array" });
                const sheet = workbook.Sheets[workbook.SheetNames[0]];
                const json = XLSX.utils.sheet_to_json(sheet);

                if (json.length > 0) {
                    mapCandidate(json[0]);
                }
            };
            reader.readAsArrayBuffer(file);
        }

    };

    const mapCandidate = (data) => {
        setCandidate((prev) => ({
            ...prev,
            skills: data.skills || "",
            experience_years: data.experience_years || "",
            preferred_locations: data.preferred_locations || "",
            preferred_roles: data.preferred_roles || "",
            expected_salary: data.expected_salary || "",
            education: {
                degree: data.degree || "",
                field: data.field || "",
                cgpa: data.cgpa || "",
            },
        }));
    };

    return (
        <div>
            <h3>Upload Candidate (CSV / Excel)</h3>
            <input type="file" accept=".csv,.xlsx" onChange={handleFileUpload} />
        </div>
    );
}

export default CandidateUpload;

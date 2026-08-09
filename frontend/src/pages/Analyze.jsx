import { useState } from "react";
import { matchResume } from "../services/api";
import NavigationButtons from "../components/NavigationButtons";

function Analyze({ resume, onAnalysisComplete, onBack, onHome }) {
  const [jobDescription, setJobDescription] = useState("");
  const [jobFile, setJobFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleAnalyze = async () => {
    if (!jobDescription.trim() && !jobFile) {
      setError("Paste a job description or upload a PDF/DOCX file.");
      return;
    }

    setLoading(true);
    setError("");

    try {
      const result = await matchResume(
        resume.id,
        jobDescription,
        jobFile
      );

      onAnalysisComplete(result, result.job_description);
    } catch (error) {
      console.error(error);
      setError("Failed to analyze resume.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 text-white p-6 md:p-10">
      <div className="max-w-5xl mx-auto">

        <NavigationButtons
          onBack={onBack}
          onHome={onHome}
        />

        {/* Header */}

        <div className="mt-4">
          <p className="text-blue-400 text-sm font-medium tracking-wide">
            CAREER ANALYSIS
          </p>

          <h1 className="text-4xl font-bold mt-2">
            Analyze Your Resume
          </h1>

          <p className="text-slate-400 mt-2">
            Compare your resume with a target job description.
          </p>
        </div>

        {/* Selected Resume */}

        <div className="mt-8 bg-slate-900 border border-slate-800 rounded-2xl p-5 flex items-center gap-4">

          <div className="w-12 h-12 rounded-xl bg-blue-500/10 flex items-center justify-center text-2xl">
            📄
          </div>

          <div>
            <p className="text-slate-400 text-sm">
              Selected Resume
            </p>

            <p className="font-semibold mt-1">
              {resume.file_name}
            </p>
          </div>

        </div>

        {/* Job Description */}

        <div className="mt-8">

          <h2 className="text-xl font-semibold">
            Job Description
          </h2>

          <p className="text-slate-400 text-sm mt-1">
            Paste the job description or upload it as a file.
          </p>

          <textarea
            value={jobDescription}
            onChange={(e) => {
              setJobDescription(e.target.value);

              if (e.target.value) {
                setJobFile(null);
              }
            }}
            placeholder="Paste the job description here..."
            rows="12"
            className="w-full mt-5 p-5 bg-slate-900 border border-slate-800 rounded-2xl resize-none outline-none focus:border-blue-500 transition"
          />

          <div className="flex items-center gap-4 my-5">

            <div className="h-px bg-slate-800 flex-1" />

            <span className="text-slate-500 text-sm">
              OR
            </span>

            <div className="h-px bg-slate-800 flex-1" />

          </div>

          {/* JD Upload */}

          <label className="block border-2 border-dashed border-slate-700 hover:border-blue-500 rounded-2xl p-8 text-center cursor-pointer transition">

            <div className="text-3xl mb-3">
              📄
            </div>

            <p className="font-medium">
              {jobFile
                ? jobFile.name
                : "Upload Job Description"}
            </p>

            <p className="text-slate-500 text-sm mt-1">
              PDF or DOCX
            </p>

            <input
              type="file"
              accept=".pdf,.docx"
              className="hidden"
              onChange={(e) => {
                const file = e.target.files[0];

                if (file) {
                  setJobFile(file);
                  setJobDescription("");
                  setError("");
                }
              }}
            />

          </label>

        </div>

        {/* Error */}

        {error && (
          <div className="mt-4 bg-red-950/40 border border-red-900 rounded-xl p-4 text-red-300">
            {error}
          </div>
        )}

        {/* Analyze Button */}

        <button
          onClick={handleAnalyze}
          disabled={loading}
          className="mt-6 w-full bg-blue-600 hover:bg-blue-500 py-4 rounded-xl font-semibold cursor-pointer disabled:opacity-50 disabled:cursor-not-allowed transition"
        >
          {loading ? "Analyzing Resume..." : "Analyze Match →"}
        </button>

      </div>
    </div>
  );
}

export default Analyze;
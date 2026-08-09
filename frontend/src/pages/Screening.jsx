import { useState } from "react";
import NavigationButtons from "../components/NavigationButtons";
import { batchMatch } from "../services/api";

function Screening({
  jobDescription,
  setJobDescription,
  jobFile,
  setJobFile,
  resumeFiles,
  setResumeFiles,
  onResults,
  onBack,
  onHome,
}) {
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleResumeSelection = (e) => {
    const files = Array.from(e.target.files);

    const validFiles = files.filter((file) => {
      return (
        file.name.toLowerCase().endsWith(".pdf") ||
        file.name.toLowerCase().endsWith(".docx")
      );
    });

    if (validFiles.length > 10) {
      setError("Maximum 10 resumes are allowed.");
    } else {
      setError("");
    }

    setResumeFiles(validFiles);
  };

  const removeResume = (indexToRemove) => {
    const updated = resumeFiles.filter(
      (_, index) => index !== indexToRemove
    );

    setResumeFiles(updated);

    if (updated.length <= 10) {
      setError("");
    }
  };

  const handleScreen = async () => {
    try {
      setLoading(true);
      setError("");

      const result = await batchMatch(
        jobDescription,
        jobFile,
        resumeFiles
      );

      onResults(result);
    } catch (err) {
      console.error(err);
      setError("Failed to screen resumes.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 text-white p-10">
      <div className="max-w-5xl mx-auto">

        <NavigationButtons
          onBack={onBack}
          onHome={onHome}
        />

        <h1 className="text-4xl font-bold">
          Candidate Screening
        </h1>

        <p className="text-slate-400 mt-2">
          Screen up to 10 resumes against one job description.
        </p>

        {/* Job Description */}

        <div className="mt-10">

          <h2 className="text-2xl font-semibold mb-5">
            Job Description
          </h2>

          <textarea
            rows="10"
            value={jobDescription}
            onChange={(e) => {
              setJobDescription(e.target.value);

              if (e.target.value) {
                setJobFile(null);
              }
            }}
            placeholder="Paste Job Description..."
            className="w-full bg-slate-900 border border-slate-800 rounded-xl p-4 resize-none"
          />

          <div className="text-center text-slate-500 my-5">
            OR
          </div>

          <label className="block border-2 border-dashed border-slate-700 rounded-xl p-6 text-center cursor-pointer hover:border-blue-500">

            {jobFile
              ? jobFile.name
              : "Upload Job Description (PDF / DOCX)"}

            <input
              type="file"
              accept=".pdf,.docx"
              className="hidden"
              onChange={(e) => {
                const file = e.target.files[0];

                if (file) {
                  setJobFile(file);
                  setJobDescription("");
                }
              }}
            />

          </label>

        </div>

        {/* Resume Upload */}

        <div className="mt-12">

          <h2 className="text-2xl font-semibold mb-5">
            Upload Resumes
          </h2>

          <div className="grid md:grid-cols-2 gap-5">

            <label className="border-2 border-dashed border-slate-700 rounded-xl p-8 text-center cursor-pointer hover:border-green-500">

              📁 Upload Folder

              <input
                type="file"
                webkitdirectory=""
                directory=""
                multiple
                className="hidden"
                onChange={handleResumeSelection}
              />

            </label>

            <label className="border-2 border-dashed border-slate-700 rounded-xl p-8 text-center cursor-pointer hover:border-blue-500">

              📄 Select Multiple Files

              <input
                type="file"
                multiple
                accept=".pdf,.docx"
                className="hidden"
                onChange={handleResumeSelection}
              />

            </label>

          </div>

        </div>

        {/* Selected Resumes */}

        <div className="mt-10">

          <div className="flex justify-between items-center mb-2">

            <h2 className="text-2xl font-semibold">
              Selected Resumes ({resumeFiles.length}/10)
            </h2>

            {resumeFiles.length > 0 && (
              <span className="text-slate-400 text-sm">
                Maximum allowed: 10
              </span>
            )}

          </div>

          {error && (
            <p className="text-red-400 mb-4">
              {error}
            </p>
          )}

          {resumeFiles.length === 0 ? (
            <p className="text-slate-500">
              No resumes selected.
            </p>
          ) : (
            <div className="space-y-3 max-h-72 overflow-y-auto pr-2">

              {resumeFiles.map((file, index) => (
                <div
                  key={index}
                  className="bg-slate-900 border border-slate-800 rounded-lg p-4 flex justify-between items-center"
                >

                  <div>
                    <p>{file.name}</p>

                    <p className="text-slate-500 text-sm">
                      {(file.size / 1024).toFixed(1)} KB
                    </p>
                  </div>

                  <button
                    onClick={() => removeResume(index)}
                    className="text-red-400 hover:text-red-300 text-xl cursor-pointer"
                  >
                    ✕
                  </button>

                </div>
              ))}

            </div>
          )}

        </div>

        {/* Screen Button */}

        <button
          onClick={handleScreen}
          disabled={
            loading ||
            resumeFiles.length === 0 ||
            resumeFiles.length > 10 ||
            (!jobDescription && !jobFile)
          }
          className="mt-10 w-full bg-green-600 hover:bg-green-500 disabled:bg-slate-700 disabled:cursor-not-allowed py-4 rounded-xl font-semibold cursor-pointer"
        >
          {loading
            ? "Screening..."
            : `Screen ${resumeFiles.length} Resume${
                resumeFiles.length !== 1 ? "s" : ""
              }`}
        </button>

      </div>
    </div>
  );
}

export default Screening;
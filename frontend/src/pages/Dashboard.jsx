import { useEffect, useState } from "react";
import {
  getUserResumes,
  createResume,
  uploadResume,
} from "../services/api";
import NavigationButtons from "../components/NavigationButtons";

function Dashboard({ user, onSelectResume, onHome }) {
  const [resumes, setResumes] = useState([]);
  const [loading, setLoading] = useState(true);
  const [uploading, setUploading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    const loadResumes = async () => {
      try {
        const data = await getUserResumes(user.id);
        setResumes(data);
      } catch (error) {
        console.error(error);
        setError("Failed to load resumes.");
      } finally {
        setLoading(false);
      }
    };

    loadResumes();
  }, [user.id]);

  const handleUpload = async (e) => {
    const file = e.target.files[0];

    if (!file) return;

    setUploading(true);
    setError("");

    try {
      const resume = await createResume(user.id, file.name);

      await uploadResume(resume.id, file);

      setResumes((prev) => [...prev, resume]);
    } catch (error) {
      console.error(error);
      setError("Resume upload failed.");
    } finally {
      setUploading(false);
      e.target.value = "";
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 text-white p-6 md:p-10">
      <div className="max-w-6xl mx-auto">

        <NavigationButtons
          onBack={onHome}
          onHome={onHome}
        />

        {/* Profile Header */}

        <div className="bg-slate-900 border border-slate-800 rounded-2xl p-7 md:p-8">

          <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-6">

            <div className="flex items-center gap-5">

              <div className="w-16 h-16 rounded-full bg-blue-500/10 border border-blue-500/20 flex items-center justify-center text-2xl">
                👤
              </div>

              <div>
                <p className="text-slate-400 text-sm">
                  Welcome back
                </p>

                <h1 className="text-3xl font-bold mt-1">
                  {user.name}
                </h1>

                <p className="text-blue-400 mt-1">
                  {user.target_role}
                </p>
              </div>

            </div>

            <div className="text-left md:text-right">

              <p className="text-slate-500 text-sm">
                Profile Email
              </p>

              <p className="text-slate-300 mt-1">
                {user.email}
              </p>

            </div>

          </div>

        </div>

        {/* Resume Header */}

        <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mt-10">

          <div>
            <h2 className="text-2xl font-semibold">
              Your Resumes
            </h2>

            <p className="text-slate-400 mt-1">
              {resumes.length === 0
                ? "Upload a resume to start your career analysis."
                : `${resumes.length} resume${
                    resumes.length !== 1 ? "s" : ""
                  } available for analysis.`}
            </p>
          </div>

          <label className="bg-blue-600 hover:bg-blue-500 px-5 py-3 rounded-xl cursor-pointer font-medium transition text-center">

            {uploading ? "Uploading..." : "+ Upload Resume"}

            <input
              type="file"
              accept=".pdf,.docx"
              onChange={handleUpload}
              disabled={uploading}
              className="hidden"
            />

          </label>

        </div>

        {error && (
          <p className="text-red-400 mt-4">
            {error}
          </p>
        )}

        {/* Resume List */}

        {loading ? (

          <div className="mt-8 bg-slate-900 border border-slate-800 rounded-2xl p-10 text-center">
            <p className="text-slate-400">
              Loading resumes...
            </p>
          </div>

        ) : resumes.length === 0 ? (

          <div className="mt-8 border-2 border-dashed border-slate-800 rounded-2xl p-12 text-center">

            <div className="text-4xl mb-4">
              📄
            </div>

            <h3 className="text-xl font-semibold">
              No resumes yet
            </h3>

            <p className="text-slate-400 mt-2">
              Upload your PDF or DOCX resume to begin.
            </p>

          </div>

        ) : (

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5 mt-8">

            {resumes.map((resume) => (

              <div
                key={resume.id}
                className="group bg-slate-900 border border-slate-800 rounded-2xl p-6 hover:border-blue-500/60 hover:-translate-y-1 transition-all duration-300"
              >

                <div className="flex items-start justify-between">

                  <div className="w-12 h-12 rounded-xl bg-blue-500/10 flex items-center justify-center text-2xl">
                    📄
                  </div>

                  <span className="text-xs text-slate-600">
                    RESUME
                  </span>

                </div>

                <h3 className="font-semibold mt-5 truncate">
                  {resume.file_name}
                </h3>

                <p className="text-slate-500 text-sm mt-1">
                  Ready for analysis
                </p>

                <button
                  onClick={() => onSelectResume(resume)}
                  className="mt-6 w-full bg-slate-800 hover:bg-blue-600 py-2.5 rounded-xl font-medium transition cursor-pointer"
                >
                  Select Resume →
                </button>

              </div>

            ))}

          </div>

        )}

      </div>
    </div>
  );
}

export default Dashboard;
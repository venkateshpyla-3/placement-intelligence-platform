import { useEffect, useState } from "react";

import ModeSelection from "./pages/ModeSelection";
import Welcome from "./pages/Welcome";
import Dashboard from "./pages/Dashboard";
import Analyze from "./pages/Analyze";
import Results from "./pages/Results";
import Screening from "./pages/Screening";
import RecruiterResults from "./pages/RecruiterResults";

import { getUser } from "./services/api";

function App() {
  // -----------------------------
  // Common
  // -----------------------------

  const [mode, setMode] = useState(null);

  // -----------------------------
  // Candidate Flow
  // -----------------------------

  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  const [selectedResume, setSelectedResume] = useState(null);
  const [jobDescription, setJobDescription] = useState("");
  const [analysis, setAnalysis] = useState(null);

  // -----------------------------
  // Recruiter Flow
  // -----------------------------

  const [screeningResults, setScreeningResults] = useState(null);
  const [screeningJobDescription, setScreeningJobDescription] = useState("");
  const [screeningJobFile, setScreeningJobFile] = useState(null);
  const [screeningResumeFiles, setScreeningResumeFiles] = useState([]);

  // -----------------------------
  // Load User
  // -----------------------------

  useEffect(() => {
    const loadUser = async () => {
      const userId = localStorage.getItem("user_id");

      if (!userId) {
        setLoading(false);
        return;
      }

      try {
        const existingUser = await getUser(userId);

        if (existingUser) {
          setUser(existingUser);
        } else {
          localStorage.removeItem("user_id");
        }
      } catch (error) {
        console.error("Failed to load user:", error);
        localStorage.removeItem("user_id");
      } finally {
        setLoading(false);
      }
    };

    loadUser();
  }, []);

  // -----------------------------
  // Go Home
  // -----------------------------

  const goHome = () => {
    setMode(null);

    // Candidate
    setSelectedResume(null);
    setJobDescription("");
    setAnalysis(null);

    // Recruiter
    setScreeningResults(null);
    setScreeningJobDescription("");
    setScreeningJobFile(null);
    setScreeningResumeFiles([]);
  };

  // -----------------------------
  // Mode Selection
  // -----------------------------

  if (!mode) {
    return <ModeSelection onSelectMode={setMode} />;
  }

  // -----------------------------
  // Resume Analysis
  // -----------------------------

  if (mode === "analysis") {
    if (loading) {
      return (
        <div className="min-h-screen bg-slate-950 text-white flex items-center justify-center">
          Loading...
        </div>
      );
    }

    if (!user) {
      return (
        <Welcome
          onUserCreated={setUser}
          onHome={goHome}
        />
      );
    }

    if (!selectedResume) {
      return (
        <Dashboard
          user={user}
          onSelectResume={setSelectedResume}
          onHome={goHome}
        />
      );
    }

    if (!analysis) {
      return (
        <Analyze
          resume={selectedResume}
          onBack={() => setSelectedResume(null)}
          onHome={goHome}
          onAnalysisComplete={(result, jd) => {
            setAnalysis(result);
            setJobDescription(jd);
          }}
        />
      );
    }

    return (
      <Results
        result={analysis}
        resume={selectedResume}
        jobDescription={jobDescription}
        onBack={() => {
          setAnalysis(null);
          setJobDescription("");
        }}
        onHome={goHome}
      />
    );
  }

  // -----------------------------
  // Resume Screening
  // -----------------------------

  if (mode === "screening") {
    if (!screeningResults) {
      return (
        <Screening
          jobDescription={screeningJobDescription}
          setJobDescription={setScreeningJobDescription}
          jobFile={screeningJobFile}
          setJobFile={setScreeningJobFile}
          resumeFiles={screeningResumeFiles}
          setResumeFiles={setScreeningResumeFiles}
          onResults={setScreeningResults}
          onBack={goHome}
          onHome={goHome}
        />
      );
    }

    return (
      <RecruiterResults
        results={screeningResults}
        onBack={() => setScreeningResults(null)}
        onHome={goHome}
      />
    );
  }

  return null;
}

export default App;
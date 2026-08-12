import { useState } from "react";
import NavigationButtons from "../components/NavigationButtons";
import { exportScreeningResults } from "../services/api";

function RecruiterResults({ results, onBack, onHome }) {
  const [expanded, setExpanded] = useState(null);
  const [exporting, setExporting] = useState(false);

  const handleExport = async () => {
    try {
      setExporting(true);

      const blob = await exportScreeningResults(results);

      const url = window.URL.createObjectURL(blob);

      const link = document.createElement("a");

      link.href = url;
      link.download = "RoleSight_Screening_Results.xlsx";

      document.body.appendChild(link);

      link.click();

      link.remove();

      window.URL.revokeObjectURL(url);
    } catch (error) {
      console.error("Excel export failed:", error);
      alert("Failed to export screening results.");
    } finally {
      setExporting(false);
    }
  };

  return (
    <div className="min-h-screen bg-[#080d1c] text-white">
      <div className="max-w-6xl mx-auto px-6 py-10">

        <NavigationButtons
          onBack={onBack}
          onHome={onHome}
        />

        {/* Header */}

        <div className="mt-2">

          <h1 className="text-4xl font-bold">
            Candidate Screening Results
          </h1>

          <div className="flex justify-end mt-5">

            <button
              onClick={handleExport}
              disabled={exporting}
              className="bg-blue-600 hover:bg-blue-500 px-5 py-2.5 rounded-lg font-medium cursor-pointer disabled:opacity-50"
            >
              {exporting
                ? "Exporting..."
                : "📊 Export to Excel"}
            </button>

          </div>

        </div>

        {/* Summary */}

        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mt-8">

          <SummaryCard
            title="Uploaded"
            value={results.total_uploaded}
          />

          <SummaryCard
            title="Processed"
            value={results.processed_resumes}
          />

          <SummaryCard
            title="Failed"
            value={results.failed_resumes}
          />

          <SummaryCard
            title="Time"
            value={`${results.processing_time_seconds}s`}
          />

        </div>

        {/* Ranking */}

        <div className="mt-10 space-y-5">

          {results.results.map((candidate) => {

            const analysis = candidate.analysis;

            const isOpen = expanded === candidate.rank;

            return (

              <div
                key={candidate.rank}
                onClick={() =>
                  setExpanded(
                    isOpen ? null : candidate.rank
                  )
                }
                className="bg-slate-900 border border-slate-800 rounded-xl p-6 cursor-pointer hover:border-blue-500 transition"
              >

                {/* Top Row */}

                <div className="flex justify-between items-center">

                  <div>

                    <h2 className="text-xl font-semibold flex items-center gap-2">

                      {candidate.rank === 1 && "🥇"}
                      {candidate.rank === 2 && "🥈"}
                      {candidate.rank === 3 && "🥉"}

                      <span>
                        #{candidate.rank} • {candidate.filename}
                      </span>

                    </h2>

                    <p className="text-slate-400 mt-1">
                      Click to{" "}
                      {isOpen ? "hide" : "view"} details
                    </p>

                  </div>

                  <div className="text-right">

                    <p className="text-slate-400">
                      Overall Match
                    </p>

                    <p className="text-4xl font-bold">
                      {analysis.overall_match_score}%
                    </p>

                  </div>

                </div>

                {/* Scores */}

                <div className="grid grid-cols-3 gap-4 mt-6">

                  <MiniScore
                    title="Skill"
                    score={analysis.skill_score}
                  />

                  <MiniScore
                    title="Projects"
                    score={analysis.project_relevance}
                  />

                  <MiniScore
                    title="Experience"
                    score={analysis.experience_relevance}
                  />

                </div>

                {/* Counts */}

                <div className="flex gap-8 mt-5 text-sm text-slate-300">

                  <p>
                    Matched Skills:{" "}
                    {analysis.matched_skills.length}
                  </p>

                  <p>
                    Missing Skills:{" "}
                    {analysis.missing_skills.length}
                  </p>

                  <p>
                    Extra Skills:{" "}
                    {analysis.extra_skills.length}
                  </p>

                </div>

                {/* Expanded */}

                {isOpen && (

                  <div className="border-t border-slate-800 mt-6 pt-6">

                    <SkillSection
                      title="Matched Skills"
                      skills={analysis.matched_skills}
                    />

                    <SkillSection
                      title="Missing Skills"
                      skills={analysis.missing_skills}
                    />

                    <SkillSection
                      title="Extra Skills"
                      skills={analysis.extra_skills}
                    />

                    <div className="mt-6">

                      <h3 className="font-semibold mb-3">
                        Project Scores
                      </h3>

                      {analysis.project_scores.map(
                        (project, index) => (

                          <div
                            key={index}
                            className="flex justify-between border-b border-slate-800 py-2"
                          >

                            <span>
                              {project.title}
                            </span>

                            <span>
                              {project.score}%
                            </span>

                          </div>

                        )
                      )}

                    </div>

                  </div>

                )}

              </div>

            );

          })}

        </div>

        {/* Failed */}

        {results.errors.length > 0 && (

          <div className="mt-10">

            <h2 className="text-2xl font-semibold mb-5">
              Failed Files
            </h2>

            <div className="space-y-3">

              {results.errors.map((file, index) => (

                <div
                  key={index}
                  className="bg-red-950 border border-red-800 rounded-lg p-4"
                >

                  <p className="font-semibold">
                    {file.filename}
                  </p>

                  <p className="text-red-300 mt-1">
                    {file.reason}
                  </p>

                </div>

              ))}

            </div>

          </div>

        )}

      </div>
    </div>
  );
}

function SummaryCard({ title, value }) {
  return (
    <div className="bg-slate-900 border border-slate-800 rounded-xl p-5">

      <p className="text-slate-400">
        {title}
      </p>

      <p className="text-2xl font-bold mt-2">
        {value}
      </p>

    </div>
  );
}

function MiniScore({ title, score }) {
  return (
    <div className="bg-slate-800 rounded-lg p-4">

      <p className="text-slate-400">
        {title}
      </p>

      <p className="text-2xl font-bold mt-1">
        {score}%
      </p>

    </div>
  );
}

function SkillSection({ title, skills }) {
  return (
    <div className="mb-6">

      <h3 className="font-semibold mb-3">
        {title}
      </h3>

      {skills.length === 0 ? (

        <p className="text-slate-500">
          None
        </p>

      ) : (

        <div className="flex flex-wrap gap-2">

          {skills.map((skill) => (

            <span
              key={skill}
              className="bg-slate-800 px-3 py-1 rounded-full text-sm"
            >
              {skill}
            </span>

          ))}

        </div>

      )}

    </div>
  );
}

export default RecruiterResults;
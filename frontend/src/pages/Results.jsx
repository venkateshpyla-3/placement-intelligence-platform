import AskAISection from "../components/AskAISection";
import NavigationButtons from "../components/NavigationButtons";

function Results({
  result,
  resume,
  jobDescription,
  onBack,
  onHome,
}) {
  const analysis = result.analysis;
  const feedback = result.feedback;

  const SkillList = ({ title, skills, type }) => {
    const styles = {
      matched: "border-green-500/20",
      missing: "border-red-500/20",
      extra: "border-blue-500/20",
    };

    const badgeStyles = {
      matched: "bg-green-500/10 text-green-300",
      missing: "bg-red-500/10 text-red-300",
      extra: "bg-blue-500/10 text-blue-300",
    };

    return (
      <div
        className={`bg-slate-900 border ${
          styles[type]
        } rounded-xl p-6`}
      >
        <h2 className="text-xl font-semibold mb-4">
          {title}
        </h2>

        {skills.length === 0 ? (
          <p className="text-slate-500 text-sm">
            None detected
          </p>
        ) : (
          <div className="flex flex-wrap gap-2">
            {skills.map((skill) => (
              <span
                key={skill}
                className={`px-3 py-1 rounded-full text-sm ${
                  badgeStyles[type]
                }`}
              >
                {skill}
              </span>
            ))}
          </div>
        )}
      </div>
    );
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

          <h1 className="text-3xl md:text-4xl font-bold mt-2">
            Match Analysis
          </h1>

          <p className="text-slate-400 mt-1">
            {resume.file_name}
          </p>
        </div>

        {/* Overall Score */}

        <div className="relative overflow-hidden bg-slate-900 border border-blue-500/20 rounded-2xl p-8 mt-8 text-center">

          <div className="absolute inset-0 bg-blue-500/5 pointer-events-none" />

          <p className="text-slate-400 relative">
            Overall Match Score
          </p>

          <p className="text-6xl md:text-7xl font-bold mt-3 relative">
            {analysis.overall_match_score}%
          </p>

          <p className="text-slate-500 text-sm mt-2 relative">
            Resume compatibility with this job description
          </p>

        </div>

        {/* Individual Scores */}

        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mt-4">

          <ScoreCard
            title="Skill Score"
            score={analysis.skill_score}
          />

          <ScoreCard
            title="Project Relevance"
            score={analysis.project_relevance}
          />

          <ScoreCard
            title="Experience Relevance"
            score={analysis.experience_relevance}
          />

        </div>

        {/* Skills */}

        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mt-8">

          <SkillList
            title="Matched Skills"
            skills={analysis.matched_skills}
            type="matched"
          />

          <SkillList
            title="Missing Skills"
            skills={analysis.missing_skills}
            type="missing"
          />

          <SkillList
            title="Extra Skills"
            skills={analysis.extra_skills}
            type="extra"
          />

        </div>

        {/* Feedback */}

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mt-8">

          {/* Strengths */}

          <div className="bg-slate-900 border border-green-500/20 rounded-xl p-6">

            <div className="flex items-center gap-2 mb-4">
              <span className="text-green-400">
                ✓
              </span>

              <h2 className="text-xl font-semibold">
                Strengths
              </h2>
            </div>

            {feedback.strengths.length === 0 ? (
              <p className="text-slate-500">
                No strengths identified.
              </p>
            ) : (
              <ul className="space-y-3 text-slate-300">

                {feedback.strengths.map((item, index) => (
                  <li
                    key={index}
                    className="flex gap-3"
                  >
                    <span className="text-green-400 mt-1">
                      •
                    </span>

                    <span>
                      {item}
                    </span>
                  </li>
                ))}

              </ul>
            )}

          </div>

          {/* Improvements */}

          <div className="bg-slate-900 border border-orange-500/20 rounded-xl p-6">

            <div className="flex items-center gap-2 mb-4">
              <span className="text-orange-400">
                !
              </span>

              <h2 className="text-xl font-semibold">
                Areas for Improvement
              </h2>
            </div>

            <ul className="space-y-3 text-slate-300">

              {feedback.areas_for_improvement.map(
                (item, index) => (
                  <li
                    key={index}
                    className="flex gap-3"
                  >
                    <span className="text-orange-400 mt-1">
                      •
                    </span>

                    <span>
                      {item}
                    </span>
                  </li>
                )
              )}

            </ul>

          </div>

        </div>

        {/* Most Relevant Project */}

        {feedback.most_relevant_project && (
          <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 mt-4">

            <div className="flex justify-between items-start gap-4">

              <div>
                <p className="text-slate-400 text-sm">
                  Most Relevant Project
                </p>

                <h2 className="text-xl font-semibold mt-2">
                  {feedback.most_relevant_project.title}
                </h2>
              </div>

              <div className="text-right shrink-0">

                <p className="text-2xl font-bold">
                  {feedback.most_relevant_project.score}%
                </p>

                <p className="text-slate-500 text-xs">
                  Relevance
                </p>

              </div>

            </div>

          </div>
        )}

        {/* Ask AI */}

        <AskAISection
          analysis={analysis}
          jobDescription={jobDescription}
          resumeId={resume.id}
        />

      </div>
    </div>
  );
}

function ScoreCard({ title, score }) {
  return (
    <div className="bg-slate-900 border border-slate-800 rounded-xl p-6">

      <div className="flex justify-between items-center">

        <p className="text-slate-400">
          {title}
        </p>

        <p className="text-2xl font-bold">
          {score}%
        </p>

      </div>

      <div className="w-full h-2 bg-slate-800 rounded-full mt-4 overflow-hidden">

        <div
          className="h-full bg-blue-500 rounded-full transition-all"
          style={{
            width: `${Math.min(Math.max(score, 0), 100)}%`,
          }}
        />

      </div>

    </div>
  );
}

export default Results;
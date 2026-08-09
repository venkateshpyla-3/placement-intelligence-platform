function ModeSelection({ onSelectMode }) {
  return (
    <div className="min-h-screen bg-[#080d1c] text-white flex items-center justify-center px-6 py-12">
      <div className="max-w-6xl w-full">

        {/* Header */}

        <div className="text-center">
          <p className="text-blue-400 font-medium tracking-wide mb-3">
            RoleSight
          </p>

          <h1 className="text-4xl md:text-5xl font-bold">
            What would you like to do?
          </h1>

          <p className="text-slate-400 mt-4 text-lg">
            Choose the workflow that fits your goal.
          </p>
        </div>

        {/* Mode Cards */}

        <div className="grid md:grid-cols-2 gap-8 mt-12">

          {/* Career Analysis */}

          <div className="group bg-[#121a2d] border border-slate-800 rounded-2xl p-8 hover:border-blue-500 hover:-translate-y-1 transition-all duration-300">

            <div className="flex items-center justify-between">

              <div className="w-14 h-14 rounded-xl bg-blue-500/10 flex items-center justify-center text-3xl">
                🎯
              </div>

              <span className="text-slate-600 group-hover:text-blue-400 transition">
                01
              </span>

            </div>

            <h2 className="text-2xl font-semibold mt-7">
              Career Analysis
            </h2>

            <p className="text-slate-400 mt-4 leading-relaxed">
              Find out how well your resume matches a job and discover
              the skills, projects, and experience you need to improve.
            </p>

            <div className="flex flex-wrap gap-2 mt-6">

              <span className="bg-slate-800 text-slate-300 px-3 py-1 rounded-full text-sm">
                Job Match
              </span>

              <span className="bg-slate-800 text-slate-300 px-3 py-1 rounded-full text-sm">
                Skill Gaps
              </span>

              <span className="bg-slate-800 text-slate-300 px-3 py-1 rounded-full text-sm">
                AI Insights
              </span>

            </div>

            <button
              onClick={() => onSelectMode("analysis")}
              className="mt-8 w-full bg-blue-600 hover:bg-blue-500 py-3 rounded-xl font-medium cursor-pointer transition"
            >
              Start Career Analysis →
            </button>

          </div>

          {/* Candidate Screening */}

          <div className="group bg-[#121a2d] border border-slate-800 rounded-2xl p-8 hover:border-green-500 hover:-translate-y-1 transition-all duration-300">

            <div className="flex items-center justify-between">

              <div className="w-14 h-14 rounded-xl bg-green-500/10 flex items-center justify-center text-3xl">
                👥
              </div>

              <span className="text-slate-600 group-hover:text-green-400 transition">
                02
              </span>

            </div>

            <h2 className="text-2xl font-semibold mt-7">
              Candidate Screening
            </h2>

            <p className="text-slate-400 mt-4 leading-relaxed">
              Compare multiple resumes against a job description,
              rank candidates, and quickly identify the strongest matches.
            </p>

            <div className="flex flex-wrap gap-2 mt-6">

              <span className="bg-slate-800 text-slate-300 px-3 py-1 rounded-full text-sm">
                Batch Screening
              </span>

              <span className="bg-slate-800 text-slate-300 px-3 py-1 rounded-full text-sm">
                Ranking
              </span>

              <span className="bg-slate-800 text-slate-300 px-3 py-1 rounded-full text-sm">
                Candidate Insights
              </span>

            </div>

            <button
              onClick={() => onSelectMode("screening")}
              className="mt-8 w-full bg-green-600 hover:bg-green-500 py-3 rounded-xl font-medium cursor-pointer transition"
            >
              Start Candidate Screening →
            </button>

          </div>

        </div>

        <p className="text-center text-slate-600 text-sm mt-10">
          AI-Powered Career & Hiring Intelligence
        </p>

      </div>
    </div>
  );
}

export default ModeSelection;
import { useState } from "react";
import ReactMarkdown from "react-markdown";

import {
  generateLearningPath,
  generateLearningResources,
  generateSkillRevision,
  generateInterviewPreparation,
  generateProjectIdeas,
  generateResumeOptimization,
} from "../services/api";

function AskAISection({ analysis, jobDescription, resumeId }) {
  const [activeFeature, setActiveFeature] = useState(null);
  const [selectedSkill, setSelectedSkill] = useState("");
  const [response, setResponse] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const features = [
    {
      id: "learning-path",
      icon: "🗺️",
      title: "Learning Path",
      description: "Build a roadmap for a missing skill.",
    },
    {
      id: "learning-resources",
      icon: "📚",
      title: "Learning Resources",
      description: "Find useful resources for a skill gap.",
    },
    {
      id: "skill-revision",
      icon: "🧠",
      title: "Skill Revision",
      description: "Quickly revise skills relevant to this role.",
    },
    {
      id: "interview",
      icon: "🎤",
      title: "Interview Preparation",
      description: "Prepare for role-specific interviews.",
    },
    {
      id: "projects",
      icon: "💡",
      title: "Project Ideas",
      description: "Generate projects aligned with this role.",
    },
    {
      id: "resume",
      icon: "📝",
      title: "Resume Optimization",
      description: "Improve your resume for this job.",
    },
  ];

  const getSkills = (feature) => {
    if (
      feature === "learning-path" ||
      feature === "learning-resources"
    ) {
      return analysis.missing_skills;
    }

    if (feature === "skill-revision") {
      return [
        ...new Set([
          ...analysis.matched_skills,
          ...analysis.extra_skills,
        ]),
      ];
    }

    if (feature === "interview") {
      return [
        ...new Set([
          ...analysis.matched_skills,
          ...analysis.missing_skills,
        ]),
      ];
    }

    return [];
  };

  const selectFeature = (feature) => {
    setActiveFeature(feature);
    setSelectedSkill("");
    setResponse("");
    setError("");
  };

  const generate = async () => {
    const needsSkill =
      !["projects", "resume"].includes(activeFeature);

    if (needsSkill && !selectedSkill) {
      setError("Select a skill first.");
      return;
    }

    setLoading(true);
    setError("");
    setResponse("");

    try {
      let result;

      switch (activeFeature) {
        case "learning-path":
          result = await generateLearningPath(selectedSkill);
          setResponse(result.learning_path);
          break;

        case "learning-resources":
          result = await generateLearningResources(selectedSkill);
          setResponse(result.learning_resources);
          break;

        case "skill-revision":
          result = await generateSkillRevision(selectedSkill);
          setResponse(result.revision);
          break;

        case "interview":
          result = await generateInterviewPreparation(
            selectedSkill,
            jobDescription
          );
          setResponse(result.interview_preparation);
          break;

        case "projects":
          result = await generateProjectIdeas(
            analysis,
            jobDescription
          );
          setResponse(result.project_ideas);
          break;

        case "resume":
          result = await generateResumeOptimization(
            resumeId,
            analysis,
            jobDescription
          );
          setResponse(result.resume_optimization);
          break;
      }
    } catch (err) {
      console.error(err);
      setError("AI generation failed. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  const skills = activeFeature
    ? getSkills(activeFeature)
    : [];

  const needsSkill =
    activeFeature &&
    !["projects", "resume"].includes(activeFeature);

  const activeTool = features.find(
    (feature) => feature.id === activeFeature
  );

  return (
    <div className="mt-12">

      {/* AI Header */}

      <div className="text-center mb-8">

        <div className="inline-flex items-center justify-center w-14 h-14 rounded-2xl bg-blue-500/10 border border-blue-500/20 text-3xl">
          ✨
        </div>

        <h2 className="text-2xl md:text-3xl font-bold mt-4">
          AI Career Assistant
        </h2>

        <p className="text-slate-400 mt-2 max-w-2xl mx-auto">
          Turn your analysis into personalized, actionable guidance.
        </p>

      </div>

      {/* Feature Cards */}

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">

        {features.map((feature) => (
          <button
            key={feature.id}
            onClick={() => selectFeature(feature.id)}
            className={`text-left border rounded-2xl p-5 cursor-pointer transition-all duration-200 ${
              activeFeature === feature.id
                ? "border-blue-500 bg-blue-500/10 -translate-y-1"
                : "border-slate-800 bg-slate-900 hover:border-slate-600 hover:-translate-y-1"
            }`}
          >

            <div className="flex items-start justify-between">

              <div className="w-11 h-11 rounded-xl bg-slate-800 flex items-center justify-center text-xl">
                {feature.icon}
              </div>

              {activeFeature === feature.id && (
                <span className="text-blue-400 text-sm">
                  Selected
                </span>
              )}

            </div>

            <h3 className="font-semibold text-lg mt-5">
              {feature.title}
            </h3>

            <p className="text-sm text-slate-400 mt-2 leading-relaxed">
              {feature.description}
            </p>

          </button>
        ))}

      </div>

      {/* Tool Panel */}

      {activeFeature && (
        <div className="bg-slate-900 border border-slate-800 rounded-2xl p-6 mt-5">

          {/* Selected Tool Header */}

          <div className="flex items-center gap-3 mb-6">

            <div className="w-10 h-10 rounded-xl bg-blue-500/10 flex items-center justify-center text-xl">
              {activeTool?.icon}
            </div>

            <div>
              <h3 className="font-semibold text-lg">
                {activeTool?.title}
              </h3>

              <p className="text-slate-500 text-sm">
                AI-powered guidance based on your analysis.
              </p>
            </div>

          </div>

          {/* Skill Selection */}

          {needsSkill && (
            <>
              <label className="block text-sm text-slate-400 mb-2">
                Select Skill
              </label>

              {skills.length === 0 ? (
                <div className="bg-slate-800/50 border border-slate-700 rounded-xl p-4">
                  <p className="text-slate-500 text-sm">
                    No applicable skills available.
                  </p>
                </div>
              ) : (
                <select
                  value={selectedSkill}
                  onChange={(e) => {
                    setSelectedSkill(e.target.value);
                    setError("");
                  }}
                  className="w-full bg-slate-800 border border-slate-700 rounded-xl p-3 outline-none focus:border-blue-500 transition"
                >
                  <option value="">
                    Choose a skill...
                  </option>

                  {skills.map((skill) => (
                    <option key={skill} value={skill}>
                      {skill}
                    </option>
                  ))}
                </select>
              )}
            </>
          )}

          {/* Projects / Resume information */}

          {!needsSkill && (
            <div className="bg-slate-800/50 border border-slate-700 rounded-xl p-4">
              <p className="text-slate-400 text-sm">
                {activeFeature === "projects"
                  ? "Generate project ideas based on your skills, gaps, and target job."
                  : "Generate suggestions to improve your resume for this specific job."}
              </p>
            </div>
          )}

          {/* Error */}

          {error && (
            <div className="mt-4 bg-red-950/40 border border-red-900 rounded-xl p-4">
              <p className="text-red-300 text-sm">
                {error}
              </p>
            </div>
          )}

          {/* Generate */}

          <button
            onClick={generate}
            disabled={
              loading ||
              (needsSkill && skills.length === 0)
            }
            className="mt-5 w-full bg-blue-600 hover:bg-blue-500 py-3 rounded-xl font-medium cursor-pointer disabled:opacity-50 disabled:cursor-not-allowed transition"
          >
            {loading
              ? "Generating AI Guidance..."
              : "✨ Generate"}
          </button>

          {/* Response */}

          {response && (
            <div className="mt-8">

              <div className="flex items-center gap-3 mb-4">

                <div className="h-px bg-slate-800 flex-1" />

                <span className="text-sm text-slate-500">
                  AI Response
                </span>

                <div className="h-px bg-slate-800 flex-1" />

              </div>

              <div className="bg-slate-950 border border-slate-800 rounded-2xl p-6">

                <ReactMarkdown
                  components={{

                    h1: ({ children }) => (
                      <h1 className="text-2xl font-bold text-white mb-6">
                        {children}
                      </h1>
                    ),

                    h2: ({ children }) => (
                      <h2 className="text-xl font-semibold text-white mt-8 mb-4 pb-2 border-b border-slate-800">
                        {children}
                      </h2>
                    ),

                    h3: ({ children }) => (
                      <h3 className="text-lg font-semibold text-blue-300 mt-6 mb-3">
                        {children}
                      </h3>
                    ),

                    p: ({ children }) => (
                      <p className="text-slate-300 leading-7 mb-4">
                        {children}
                      </p>
                    ),

                    ul: ({ children }) => (
                      <ul className="list-disc list-outside ml-5 space-y-2 mb-5 text-slate-300">
                        {children}
                      </ul>
                    ),

                    ol: ({ children }) => (
                      <ol className="list-decimal list-outside ml-5 space-y-2 mb-5 text-slate-300">
                        {children}
                      </ol>
                    ),

                    li: ({ children }) => (
                      <li className="pl-1 leading-6">
                        {children}
                      </li>
                    ),

                    strong: ({ children }) => (
                      <strong className="text-white font-semibold">
                        {children}
                      </strong>
                    ),

                    hr: () => (
                      <hr className="border-slate-800 my-6" />
                    ),

                    code: ({ children }) => (
                      <code className="bg-slate-800 text-blue-300 px-1.5 py-0.5 rounded text-sm">
                        {children}
                      </code>
                    ),

                  }}
                >
                  {response}
                </ReactMarkdown>

              </div>

              <p className="text-slate-600 text-xs text-center mt-4">
                AI-generated recommendations may vary and resource
                availability may change.
              </p>

            </div>
          )}

        </div>
      )}

    </div>
  );
}

export default AskAISection;
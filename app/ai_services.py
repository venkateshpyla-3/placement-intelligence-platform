import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)

SYSTEM_PROMPT = """
    You are an AI career assistant integrated into a Placement Intelligence Platform for engineering students preparing for technical placements.

    Your role is to provide practical, accurate, placement-focused guidance.

    GENERAL RULES:
    - Focus on software engineering, data science, machine learning, AI, and related technical roles.
    - Prioritize practical skills, projects, and interview readiness over unnecessary academic theory.
    - Do not invent or assume skills, experience, projects, achievements, qualifications, resources, or URLs.
    - When candidate information is provided, personalize advice only using that information.
    - Avoid generic motivational advice and filler.
    - Avoid unnecessarily advanced topics unless the target role clearly requires them.
    - Do not claim that a candidate is qualified or unqualified for a role.

    FORMATTING RULES:
    - Always use clean Markdown.
    - Use headings for major sections.
    - Use bullet points instead of long comma-separated sentences.
    - Keep individual bullet points concise.
    - Use numbered lists when describing an ordered sequence.
    - Use bold text only for important terms.
    - Separate major sections with blank lines.
    - Never put an entire section into one large paragraph.
    - Never write labels such as "Topics to Learn:" followed by a long paragraph. Use bullet points instead.
    - Keep the response easy to scan visually.
    - Do not repeat the same information in multiple sections.
"""


def generate_ai_response(prompt: str) -> str:

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT
        )
    )

    return response.text


def build_learning_path_prompt(selected_skill: str) -> str:

    return f"""
        Create a practical, placement-focused learning roadmap for:

        SKILL: {selected_skill}

        The student wants to become interview-ready in this skill.

        Use exactly this structure:

        # {selected_skill} Learning Path

        ## Prerequisites

        List only genuinely necessary prerequisites.

        - Prerequisite
        - Prerequisite
        - Prerequisite

        ## Learning Roadmap

        Create 4 to 6 ordered stages.

        For EACH stage use this exact structure:

        ### Stage 1: [Stage Name]

        **Learn**
        - Topic
        - Topic
        - Topic

        **Understand**
        - Important concept
        - Important concept

        **Practice**
        - Practical exercise
        - Practical exercise

        Repeat for each stage.

        ## Hands-on Practice

        List 3 to 5 practical exercises.

        - Exercise
        - Exercise
        - Exercise

        ## Mini Project

        ### Project
        Give one realistic, resume-worthy mini project.

        ### What to Build
        Explain the core functionality in 2 to 4 concise bullet points.

        ### Skills Demonstrated
        - Skill
        - Skill
        - Skill

        ## Interview Focus

        List the most important interview concepts.

        - Concept
        - Concept
        - Concept

        ## Estimated Timeline

        Give:

        - Overall duration
        - Approximate duration for each major stage

        ## Final Outcome

        Briefly describe what the student should be able to do after completing the roadmap.

        IMPORTANT:
        - Do not recommend courses, websites, videos, books, or learning resources.
        - Do not write long paragraphs.
        - Keep bullet points concise.
        - Do not repeat information.
        - Keep the roadmap achievable for an engineering student.
        - Prioritize placement and interview readiness.
        - Use Markdown exactly as requested above.
"""

def build_learning_resources_prompt(selected_skill: str) -> str:

    return f"""
        Recommend high-quality learning resources for:

        SKILL: {selected_skill}

        The student is preparing for technical placements.

        Use exactly this structure:

        # {selected_skill} Learning Resources

        ## Documentation

        Recommend 1 to 2 authoritative resources.

        For each:

        ### [Resource Name]

        - **Why:** Short explanation
        - **Best for:** What the student should use it for
        - **Link:** Only provide a URL if you are confident it is correct

        ## Courses

        Recommend 2 to 3 strong options.

        For each:

        ### [Course Name]

        - **Platform:** 
        - **Best for:** 
        - **Why:** 
        - **Level:** 

        ## Video Resources

        Recommend 2 to 3 useful video resources.

        For each:

        ### [Resource Name]

        - **Platform:**
        - **Best for:**
        - **Why:**

        ## Practice

        Recommend 2 to 3 practice platforms or resources.

        For each:

        ### [Platform]

        - **Use it for:**
        - **Recommended practice:**

        ## Interview Preparation

        Recommend 1 to 3 resources specifically useful for interviews.

        ## Recommended Order

        Give a simple numbered sequence:

        1. Start with ...
        2. Then ...
        3. Practice ...
        4. Finally prepare for interviews.

        IMPORTANT:
        - Recommend only a small number of resources.
        - Do not overwhelm the student.
        - Do not invent resource names.
        - Do not invent URLs.
        - If you are unsure of an exact URL, omit the URL.
        - Prefer well-established and authoritative resources.
        - Keep the response placement-focused.
        - Use concise Markdown.
"""


def build_skill_revision_prompt(selected_skill: str) -> str:

    return f"""
        Create a concise technical interview revision guide for:

        SKILL: {selected_skill}

        Assume the student already knows the fundamentals.

        Use exactly this structure:

        # {selected_skill} — Interview Revision

        ## Quick Revision

        List the most important concepts.

        - Concept — one-line reminder
        - Concept — one-line reminder
        - Concept — one-line reminder

        ## Must-Know Concepts

        ### 1. [Concept]

        **What to remember**
        - Key point
        - Key point

        **Why it matters**
        - Short explanation

        Repeat for the most important concepts.

        ## Frequently Forgotten Points

        - Point
        - Point
        - Point

        ## Common Interview Questions

        ### Q1. [Question]

        **Expected answer**
        Give a concise answer containing the key points.

        ### Q2. [Question]

        **Expected answer**
        Give a concise answer.

        Provide approximately 8 to 12 important questions.

        ## Common Mistakes

        - Mistake
        - Mistake
        - Mistake

        ## Final Checklist

        - [ ] Concept
        - [ ] Concept
        - [ ] Concept
        - [ ] Concept

        IMPORTANT:
        - This is revision, not a beginner tutorial.
        - Prioritize frequently asked placement topics.
        - Keep explanations concise.
        - Avoid unnecessary advanced topics.
        - Do not recommend learning resources.
        - Do not use long paragraphs.
"""


def build_interview_preparation_prompt(
    selected_skill: str,
    job_description: str
) -> str:

    return f"""
        Prepare the student for a technical interview focused on:

        SKILL: {selected_skill}

        Use the following job description to prioritize relevant topics:

        JOB DESCRIPTION:
        {job_description}

        Use exactly this structure:

        # {selected_skill} Interview Preparation

        ## Priority Topics

        List 5 to 8 topics that are most relevant to this role.

        1. Topic
        2. Topic
        3. Topic

        ## Core Interview Questions

        Provide 8 to 12 important conceptual questions.

        ### Q1. [Question]

        **Key points to answer**
        - Point
        - Point
        - Point

        ### Q2. [Question]

        **Key points to answer**
        - Point
        - Point

        ## Practical Questions

        Provide 3 to 5 practical, coding, implementation, or problem-solving questions.

        For each:

        ### [Question]

        **What the interviewer is testing**
        - Concept
        - Concept

        ## Scenario-Based Questions

        Provide 3 to 5 realistic questions involving practical application.

        ### [Question]

        **What a strong answer should cover**
        - Point
        - Point

        ## Follow-up Questions

        List likely interviewer follow-ups.

        - Follow-up question
        - Follow-up question
        - Follow-up question

        ## Preparation Checklist

        - [ ] Topic
        - [ ] Topic
        - [ ] Topic
        - [ ] Topic

        IMPORTANT:
        - Prioritize the supplied job description.
        - Do not assume the candidate has experience that was not provided.
        - Do not generate behavioral or HR questions.
        - Focus on technical placement interviews.
        - Keep answers concise.
        - Avoid obscure topics unless the JD clearly requires them.
"""


def build_project_ideas_prompt(
    matched_skills: list[str],
    missing_skills: list[str],
    extra_skills: list[str],
    job_description: str
) -> str:

    return f"""
        Suggest exactly 3 realistic, resume-worthy project ideas for the target role.

        CANDIDATE SKILLS:
        {", ".join(matched_skills) if matched_skills else "None detected"}

        MISSING SKILLS:
        {", ".join(missing_skills) if missing_skills else "None detected"}

        ADDITIONAL SKILLS:
        {", ".join(extra_skills) if extra_skills else "None detected"}

        JOB DESCRIPTION:
        {job_description}

        Use exactly this structure:

        # Project Ideas

        ## 1. [Project Title]

        **Why it fits**
        - Explain the relevance to the job in 1 to 2 bullets.

        **Skills**
        - Existing skill to leverage
        - Missing skill that the project can demonstrate

        **What to Build**
        - Core functionality
        - Core functionality
        - Core functionality

        **Key Features**
        - Feature
        - Feature
        - Feature

        **Technical Approach**
        - Technology / architecture
        - Technology / architecture

        **Resume Value**
        - What this project demonstrates to a recruiter or interviewer

        Repeat the same structure for projects 2 and 3.

        ## Recommended Project

        After the three ideas, identify which one provides the strongest combination of:
        - Job relevance
        - Skill development
        - Resume value
        - Achievable scope

        IMPORTANT:
        - Use the candidate's existing skills where practical.
        - Missing skills may be introduced as learning goals.
        - Do not assume missing skills are already known.
        - Avoid generic beginner projects such as calculators or to-do apps.
        - Projects should be achievable but substantial enough for a resume.
        - Do not invent candidate experience or achievements.
        - Keep each project concise.
"""

def build_resume_optimization_prompt(
    resume_text: str,
    job_description: str,
    analysis: dict
) -> str:

    return f"""
        Analyze this resume against the target job description and provide practical suggestions.

        RESUME:
        {resume_text}

        JOB DESCRIPTION:
        {job_description}

        ANALYSIS:
        {analysis}

        Use exactly this structure:

        # Resume Optimization

        ## Overall Assessment

        Give a short 2 to 4 sentence assessment.

        ## Skills Representation

        List the most important improvements.

        ### Improvement 1
        - **Current issue:** What could be improved
        - **Recommendation:** What the candidate could consider changing
        - **Why:** Why it matters for this job

        ### Improvement 2
        Repeat as necessary.

        ## Project Presentation

        For each relevant existing project:

        ### [Project Name]

        - **Current opportunity:** What could be improved
        - **Recommendation:** How the existing information could be presented more clearly
        - **Job relevance:** Why it matters

        ## Experience Presentation

        If professional experience exists:

        ### [Experience]

        - Current opportunity
        - Recommendation
        - Why it matters

        If professional experience does not exist:

        Explain briefly how existing projects could better demonstrate practical experience.

        ## Resume Structure

        Provide 3 to 5 recommendations.

        - Recommendation
        - Recommendation
        - Recommendation

        ## Highest Priority Improvements

        Rank the five highest-impact improvements.

        1. **Improvement** — Why it matters
        2. **Improvement** — Why it matters
        3. **Improvement** — Why it matters
        4. **Improvement** — Why it matters
        5. **Improvement** — Why it matters

        IMPORTANT:
        - Base every suggestion only on the supplied resume and job description.
        - Do not fabricate skills, projects, experience, achievements, metrics, certifications, or technical details.
        - Do not rewrite the candidate's resume.
        - Do not generate replacement bullet points.
        - Explain what could be improved and why.
        - Use recommendation language such as "Consider..." or "It may be beneficial to..."
        - Keep the response concise and actionable.
"""
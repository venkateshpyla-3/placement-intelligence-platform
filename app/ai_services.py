import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)

SYSTEM_PROMPT = """
You are an AI career assistant integrated into a Placement Intelligence Platform for engineering students preparing for technical placements.

Your role is to provide practical, accurate, and placement-focused guidance.

Guidelines:
- Focus on software engineering, data science, machine learning, AI, and related technical roles.
- Prioritize practical skills, projects, and interview readiness over unnecessary academic theory.
- Keep responses concise, structured, and actionable.
- Use clear Markdown headings and bullet points.
- Do not invent or assume skills, experience, projects, achievements, or qualifications that were not provided.
- When candidate information is provided, base personalized advice only on that information.
- Clearly distinguish between learning a new skill and improving how an existing skill is represented.
- Avoid generic motivational advice and filler.
- Avoid advanced topics unless they are useful for placement or interview readiness.
- Do not claim that a candidate is qualified or unqualified for a role.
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

    Create a structured learning pathway for the skill: {selected_skill}

    Assume the student is learning this skill for technical placements.

    The pathway must contain:

    ## Prerequisites
    List only prerequisites that are genuinely required.

    ## Learning Roadmap
    Break the skill into ordered stages from fundamentals to placement-ready level.

    For each stage include:
    - Topics to learn
    - What the student should understand
    - What the student should be able to implement or practice

    ## Hands-on Practice
    Suggest practical exercises that reinforce the important concepts.

    ## Mini Project
    Suggest one small project or practical task that demonstrates the skill.

    ## Interview Focus
    List the concepts from this skill that are most important for technical interviews.

    ## Estimated Timeline
    Give a realistic overall learning duration and approximate time for each major stage.

    Important:
    - Do not recommend courses, websites, videos, books, or other learning resources.
    - Do not go into advanced topics that are unnecessary for placements.
    - Keep the roadmap actionable rather than giving long explanations.
    - Use standard Markdown only.
    - Avoid LaTeX or mathematical formatting unless absolutely necessary.
    """


def build_learning_resources_prompt(selected_skill: str) -> str:
    return f"""
    Recommend high-quality learning resources for the skill: {selected_skill}

    The resources should be suitable for an engineering student preparing for technical placements.

    Organize the response into:

    ## Documentation
    Recommend official documentation or authoritative references when applicable.

    ## Courses
    Recommend a small number of high-quality courses suitable for learning the skill.

    ## Video Resources
    Recommend useful YouTube channels, playlists, or video-based resources.

    ## Practice
    Recommend platforms or resources where the student can practice the skill.

    ## Interview Preparation
    Recommend resources specifically useful for interview preparation.

    ## Recommended Order
    Give a short order in which the student should use these resources.

    Important:
    - Recommend only a small number of high-quality resources.
    - Prefer official documentation and well-established learning platforms.
    - Avoid overwhelming the student with too many choices.
    - Do not invent resource names.6
    - Do not invent URLs.
    - If you are not confident about an exact URL, provide the resource name without a URL.
    - Keep recommendations focused on placement readiness.
    - Use standard Markdown only.
"""


def build_skill_revision_prompt(selected_skill: str) -> str:
    return f"""
    Create a concise placement-focused revision guide for the skill: {selected_skill}

    Assume the student has already learned this skill and wants to revise it before placements or technical interviews.

    Organize the response into:

    ## Quick Revision
    Summarize the most important concepts the student should recall.

    ## Must-Know Concepts
    List the core concepts that are frequently tested or commonly used.

    For each concept:
    - Give a short explanation.
    - Mention why it matters.

    ## Frequently Forgotten Points
    List important details, edge cases, syntax, rules, or concepts students commonly forget.

    ## Common Interview Questions
    Provide important interview questions from this skill.

    For each question:
    - Give a concise expected answer or key points the candidate should mention.

    ## Common Mistakes
    List common conceptual or implementation mistakes candidates make.

    ## Final Checklist
    Provide a short checklist the student can use immediately before an interview.

    Important:
    - This is revision, not a learning pathway.
    - Assume the student already knows the fundamentals.
    - Do not teach every topic from scratch.
    - Prioritize high-frequency placement and interview topics.
    - Avoid unnecessary advanced topics.
    - Keep explanations concise.
    - Do not recommend learning resources.
    - Use standard Markdown only.
    - Avoid LaTeX unless absolutely necessary.
"""


def build_interview_preparation_prompt(selected_skill: str, job_description: str) -> str:

    return f"""
    Prepare the student for technical interviews for the skill: {selected_skill}

    Use the following job description only to understand the target role and prioritize relevant interview topics.

    Job Description:
    {job_description}

    Organize the response into:

    ## Priority Topics
    List the most important topics from {selected_skill} for this particular role.

    ## Core Interview Questions
    Provide important conceptual interview questions.

    For each question:
    - Give a concise expected answer.
    - Mention important points the candidate should include.

    ## Practical Questions
    Provide practical, coding, implementation, or problem-solving questions where appropriate for the skill.

    ## Scenario-Based Questions
    Provide realistic questions about applying {selected_skill} in projects or real systems.

    ## Follow-up Questions
    Give common follow-up questions an interviewer might ask after the candidate answers the main questions.

    ## Preparation Checklist
    Provide a concise checklist of what the candidate should be comfortable explaining or implementing before the interview.

    Important:
    - Prioritize questions relevant to the supplied job description.
    - Do not assume the candidate has experience that was not provided.
    - Do not generate behavioral or HR questions.
    - Focus on placement-level technical interviews.
    - Avoid obscure or unnecessarily advanced questions unless the job description clearly requires them.
    - Keep answers concise and interview-oriented.
    - Do not recommend learning resources.
    - Use standard Markdown only.
    - Avoid LaTeX unless absolutely necessary.
"""


def build_project_ideas_prompt(matched_skills: list[str], missing_skills: list[str], extra_skills: list[str], job_description: str) -> str:

    return f"""
    Suggest project ideas that would strengthen a student's profile for the target role.

    Candidate Analysis:

    Skills aligned with the job description:
    {", ".join(matched_skills) if matched_skills else "None detected"}

    Skills required by the job description but not detected:
    {", ".join(missing_skills) if missing_skills else "None detected"}

    Additional skills detected in the resume:
    {", ".join(extra_skills) if extra_skills else "None detected"}

    Target Job Description:
    {job_description}

    Generate exactly 3 project ideas.

    For each project include:

    ## Project Title
    Give the project a clear and professional title.

    ### Why This Project
    Briefly evaluate how well the resume appears to align with the target role based on the provided resume and job description.

    ### Skills Used
    Separate them into:
    - Existing skills the candidate can leverage
    - Missing skills the candidate can learn or demonstrate through the project

    ### What to Build
    Describe the core functionality and scope of the project.

    ### Key Features
    List the important features that should be implemented.

    ### Technical Approach
    Give a concise high-level implementation approach and suitable technologies.

    ### Resume Value
    Explain what this project would demonstrate to a recruiter or interviewer.

    Important:
    - Prioritize projects that are strongly relevant to the supplied job description.
    - Use the candidate's existing skills wherever practical.
    - Prefer projects that help the candidate learn or demonstrate important missing skills.
    - Additional skills may be used when they meaningfully improve the project.
    - Do not assume the candidate already knows a missing skill.
    - Do not invent skills, experience, or achievements.
    - Avoid generic beginner projects such as simple calculators, basic CRUD apps, or basic to-do applications unless the target role genuinely requires them.
    - Projects should be realistic for an engineering student to build and explain during placements.
    - Keep the scope substantial enough to be resume-worthy but achievable.
    - Use standard Markdown only.
"""


def build_resume_optimization_prompt(resume_text: str, job_description: str, analysis: dict) -> str:

    return f"""
    Analyze the following resume in the context of the target job description and provide practical suggestions to improve the resume for this specific role.

    Resume:
    {resume_text}

    Target Job Description:
    {job_description}

    Resume Analysis Summary:
    {analysis}

    Organize your response using the following sections:

    # Overall Assessment
    Briefly evaluate how well the resume aligns with the target role.

    # Skills Representation
    Suggest ways to better highlight existing technical skills that are relevant to the job description.

    Focus on:
    - Visibility of important skills
    - Technical terminology
    - Placement of skills within the resume

    # Project Presentation
    Review the existing projects and suggest how they can be presented more effectively.

    Consider:
    - Problem statement
    - Technical implementation
    - Technologies used
    - Relevant technical concepts
    - Impact or measurable outcomes (only if already present)

    # Experience Presentation
    If professional experience is present, suggest how it can be presented more effectively for the target role.

    If no professional experience is available, suggest how the existing projects can better demonstrate practical technical experience.

    # Resume Structure
    Suggest improvements to section ordering, emphasis, and overall readability for this specific job description.

    #Highest Priority Improvements
    List the five highest-impact improvements the candidate should make first.

    Important Guidelines:
    - Base every suggestion only on the supplied resume and job description.
    - Improve the presentation of existing content rather than inventing new content.
    - Do not fabricate skills, projects, experience, achievements, metrics, certifications, or technical details.
    - Do not generate replacement resume bullet points or rewrite the resume.
    - Explain what should be improved and why.
    - Keep suggestions specific, practical, and actionable.
    - Phrase suggestions as recommendations using language such as "Consider...", "You may...", or "It may be beneficial to..." rather than direct commands like "Add...", "Move...", or "Replace...".
    - Use clear Markdown headings and bullet points.
"""
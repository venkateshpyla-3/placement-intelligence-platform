from urllib import response

from sqlalchemy.orm import Session
from .constants import SKILL_LOOKUP
from . import models
import fitz
from docx import Document
import os
import re

from sentence_transformers import util
from .ai_models import get_embedding_model

from .resume_parser import (clean_text, prepare_resume_content, split_projects, Project)


def extract_text_from_file(file):
    file_extension = os.path.splitext(file.filename)[1].lower()

    if file_extension == ".pdf":
        pdf_document = fitz.open(stream=file.file.read(), filetype="pdf")
        text = ""

        for page in pdf_document:
            text += page.get_text()
        
        pdf_document.close()
        return clean_text(text)
    
    elif file_extension == ".docx":
        document = Document(file.file)  
        text = "\n".join(paragraph.text for paragraph in document.paragraphs)
        return clean_text(text)
    
    else:
        raise ValueError(
            f"{file.filename}: Only PDF and DOCX resumes are supported."
        )
    
    

def skill_present(skill: str, text: str) -> bool:

    if not skill or not text:
        return False

    skill = skill.strip()
    skill_lower = skill.lower()

    # Special handling for short ambiguous skills
    if skill_lower in {"r", "c"}:
        pattern = r"(?<![a-zA-Z0-9\+#])" + re.escape(skill_lower) + r"(?![a-zA-Z0-9\+#])"
        return re.search(pattern, text) is not None

    pattern = r"(?<![a-zA-Z0-9])" + re.escape(skill_lower) + r"(?![a-zA-Z0-9])"
    return re.search(pattern, text) is not None


def extract_skills_from_text(text: str):
    if not text:
        return []

    text = text.lower()
    found_skills = set()

    for alias, canonical in SKILL_LOOKUP.items():
        if skill_present(alias, text):
            found_skills.add(canonical)

    return sorted(found_skills)


#Scoring and matching 

def semantic_similarity(resume_text: str, job_text: str) -> float:
    """
    Compute semantic similarity between resume content and the job description.
    Returns the raw cosine similarity scaled to 0-100.
    """

    model = get_embedding_model()

    resume_embedding = model.encode(resume_text,convert_to_tensor=True)

    job_embedding = model.encode(job_text,convert_to_tensor=True)

    similarity = util.cos_sim(
        resume_embedding,
        job_embedding
    )

    relevance_score = round(
        similarity.item() * 100,
        2
    )

    return relevance_score


def score_projects_against_jd(projects: list[Project], job_text: str):
    """
    Compare each project independently with the Job Description.
    Returns:
    {
        "aggregate_score": float,
        "project_scores": [
            {
                "title": "...",
                "score": 91.23
            },
            ...
        ]
    }
    """

    if not projects:
        return {
            "aggregate_score": 0.0,
            "project_scores": []
        }

    project_scores = []

    for project in projects:

        score = semantic_similarity(
            project.embedding_text(),
            job_text
        )

        project_scores.append({
            "title": project.title,
            "score": score
        })

    # Highest score first
    project_scores.sort(key=lambda x: x["score"], reverse=True)


    if len(project_scores) == 1:
        aggregate_score = project_scores[0]["score"]

    else:
        best_score = project_scores[0]["score"]
        second_best_score = project_scores[1]["score"]

        aggregate_score = round(0.80 * best_score + 0.20 * second_best_score, 2)
    

    return {
        "aggregate_score": aggregate_score,
        "project_scores": project_scores
    }


def get_relevance_level(score: float) -> str:
    """
    Convert raw semantic similarity into a human-readable relevance level.

    These thresholds are calibrated for project/experience text compared
    against a complete job description.
    """

    if score < 20:
        return "Poor"

    elif score < 35:
        return "Fair"

    elif score < 50:
        return "Good"

    elif score < 65:
        return "Very Good"

    else:
        return "Excellent"


PROJECT_FEEDBACK = {
    "Poor": "The analyzed projects show low semantic relevance to the target role.",
    "Fair": "The analyzed projects show some relevance to the target role, but the alignment is limited.",
    "Good": "Your projects show good technical relevance to the target role.",
    "Very Good": "Your projects show strong technical relevance to the target role.",
    "Excellent": "Your projects show excellent technical alignment with the target role."
}


EXPERIENCE_FEEDBACK = {
    "Poor": "The identified experience shows low semantic relevance to the target role.",
    "Fair": "The identified experience shows some relevance to the target role, but the alignment is limited.",
    "Good": "Your identified experience shows good technical relevance to the target role.",
    "Very Good": "Your identified experience shows strong technical relevance to the target role.",
    "Excellent": "Your identified experience shows excellent technical alignment with the target role."
}


def generate_feedback(project_relevance: float, experience_relevance: float, matched_skills: set,
                            missing_skills: set, project_scores: list, has_projects: bool, has_experience: bool):
    """
    Convert structured analysis results into human-readable feedback.

    This function does not perform matching or scoring.
    It only interprets results produced by the analysis engine.
    """

    strengths = []
    improvements = []

    # ----------------------------------
    # Skill Feedback
    # ----------------------------------

    if matched_skills:
        strengths.append(
            f"Detected {len(matched_skills)} skills that align with the job description."
        )

    if missing_skills:
        improvements.append(
            f"{len(missing_skills)} required skills were not detected in the resume."
        )


    # ----------------------------------
    # Project Feedback
    # ----------------------------------

    project_level = None

    if has_projects:
        project_level = get_relevance_level(project_relevance)

        if project_level in {"Good", "Very Good", "Excellent"}:
            strengths.append(
                PROJECT_FEEDBACK[project_level]
            )
        else:
            improvements.append(
                PROJECT_FEEDBACK[project_level]
            )

    else:
        improvements.append(
            "A dedicated projects section could not be identified in the resume."
        )


    # ----------------------------------
    # Best Project
    # ----------------------------------

    most_relevant_project = None

    if project_scores:
        most_relevant_project = project_scores[0]

        strengths.append(
            f"'{most_relevant_project['title']}' was identified as the project "
            f"with the strongest semantic alignment to the job description."
        )


    # ----------------------------------
    # Experience Feedback
    # ----------------------------------

    experience_level = None

    if has_experience:
        experience_level = get_relevance_level(experience_relevance)

        if experience_level in {"Good", "Very Good", "Excellent"}:
            strengths.append(
                EXPERIENCE_FEEDBACK[experience_level]
            )
        else:
            improvements.append(
                EXPERIENCE_FEEDBACK[experience_level]
            )

    else:
        improvements.append("Relevant professional experience could not be identified from a dedicated experience section.")

    return {

        "project_relevance_level": project_level,
        "experience_relevance_level": experience_level,

        "strengths": strengths,
        "areas_for_improvement": improvements,

        "most_relevant_project": most_relevant_project
    }


def analyze_resume_text(resume_text: str, job_text: str, filename: str = None, include_feedback: bool = True):

    if not resume_text or not resume_text.strip():
        return {
            "error": "Resume text is empty."
        }

    if not job_text or not job_text.strip():
        return {
            "error": "Job description text is empty."
        }

    job_text = clean_text(job_text)
   
       # ----------------------------------
       # Parse resume once and reuse output
       # ----------------------------------
    resume_content = prepare_resume_content(resume_text)

    resume_skills = set(extract_skills_from_text(resume_content["rule_based_text"]))
       
    job_skills = set(extract_skills_from_text(job_text))

    matched_skills = resume_skills & job_skills
    missing_skills = job_skills - resume_skills
    extra_skills = resume_skills - job_skills

    skill_score = 0.0
    if job_skills:
        skill_score = round((len(matched_skills) / len(job_skills)) * 100, 2)

    projects = []

    if resume_content["projects_text"]:
        projects = split_projects(resume_content["projects_text"])

    project_result = score_projects_against_jd(projects,job_text)

    project_relevance = project_result["aggregate_score"]

    project_scores = project_result["project_scores"]


    experience_relevance = 0.0

    if resume_content["experience_text"]:
        experience_relevance = semantic_similarity( resume_content["experience_text"], job_text)

    # ----------------------------------
    # Overall Match Score
    # ----------------------------------

    overall_match_score = round( 0.75 * skill_score + 0.25 * project_relevance, 2)

    # Reward relevant experience without penalizing freshers
    if resume_content["experience_text"]:
        experience_credit = round(experience_relevance * 0.10, 2)
        
        overall_match_score = min( 100, round(overall_match_score + experience_credit, 2))

    feedback = None
    if include_feedback:
        feedback = generate_feedback( project_relevance=project_relevance, experience_relevance=experience_relevance, matched_skills=matched_skills, missing_skills=missing_skills,
                        project_scores=project_scores, has_projects=bool(projects), has_experience=bool(resume_content["experience_text"]))

    response = {
        "filename": filename,
        
        "analysis": {
            "overall_match_score": overall_match_score,
    
            "skill_score": skill_score,
    
            "project_relevance": project_relevance,
    
            "project_scores": project_scores,
    
            "experience_relevance": experience_relevance,
    
            "matched_skills": sorted(list(matched_skills)),
            "missing_skills": sorted(list(missing_skills)),
            "extra_skills": sorted(list(extra_skills))
        }
    }

    if include_feedback:
        response["feedback"] = feedback

    return response
    


def match_resume_with_job(db: Session, resume_id: int, job_text: str):

    resume = db.query(models.Resume).filter(models.Resume.id == resume_id).first()

    if not resume:
        return {"error": "Resume not found"}

    return analyze_resume_text(resume.resume_text, job_text, resume.file_name, include_feedback=True)
    

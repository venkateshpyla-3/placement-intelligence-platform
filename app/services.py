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
        raise ValueError("Unsupported file format")
    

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
    Compute semantic similarity between resume and job description.
    Returns a similarity score between 0 and 100.
    """

    model = get_embedding_model()

    resume_embedding = model.encode(resume_text,convert_to_tensor=True)

    job_embedding = model.encode(job_text,convert_to_tensor=True)

    similarity = util.cos_sim(
        resume_embedding,
        job_embedding
    )

    semantic_score = round(
        similarity.item() * 100,
        2
    )

    return semantic_score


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

        aggregate_score = round(0.75 * best_score + 0.25 * second_best_score, 2)
    

    return {
        "aggregate_score": aggregate_score,
        "project_scores": project_scores
    }


def match_resume_with_job(db: Session, resume_id: int, job_text: str):
    resume = db.query(models.Resume).filter(models.Resume.id == resume_id).first()

    if not resume:
        return {"error": "Resume not found"}

    if not resume.resume_text or not resume.resume_text.strip():
        return {"error": "Resume text is empty. Please upload a valid resume file."}

    if not job_text or not job_text.strip():
        return {"error": "Job description text is empty."}
    
    job_text = clean_text(job_text)

    # ----------------------------------
    # Parse resume once and reuse output
    # ----------------------------------
    resume_content = prepare_resume_content(resume.resume_text)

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

    semantic_score = 0.0

    if projects and resume_content["experience_text"]:
        semantic_score = round(0.6 * project_relevance + 0.4 * experience_relevance, 2)

    elif projects:
        semantic_score = project_relevance

    elif resume_content["experience_text"]:
        semantic_score = experience_relevance

    else:
        semantic_score = semantic_similarity(resume_content["skills_text"], job_text)


    return {
        "skill_score": skill_score,
       
        "project_relevance": project_relevance,

        "project_scores": project_scores,

        "experience_relevance": experience_relevance,

        "semantic_score": semantic_score,

        "matched_skills": sorted(list(matched_skills)),
        "missing_skills": sorted(list(missing_skills)),
        "extra_skills": sorted(list(extra_skills))
    }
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
    

def find_skill_spans(skill: str, text: str):
    """Returns list of (start, end) spans where skill matches in text.
    text is assumed already lowercased."""
    if not skill or not text:
        return []

    skill_lower = skill.strip().lower()

    if skill_lower in {"r", "c"}:
        pattern = r"(?<![a-zA-Z0-9\+#])" + re.escape(skill_lower) + r"(?![a-zA-Z0-9\+#])"
    else:
        pattern = r"(?<![a-zA-Z0-9])" + re.escape(skill_lower) + r"(?![a-zA-Z0-9])"

    return [(m.start(), m.end()) for m in re.finditer(pattern, text)]


def extract_skills_from_text(text: str):
    if not text:
        return []

    text = text.lower()

    # Step 1: collect every match, with its span, alias, and canonical skill
    all_matches = []  # (start, end, canonical, alias)
    for alias, canonical in SKILL_LOOKUP.items():
        for start, end in find_skill_spans(alias, text):
            all_matches.append((start, end, canonical, alias))

    # Step 2: longest span first, so specific multi-word aliases claim their
    # text before shorter/generic ones get a chance
    all_matches.sort(key=lambda m: (-(m[1] - m[0]), m[0]))

    # Step 3: greedily accept matches that don't overlap anything already claimed
    claimed = []  # list of (start, end)
    found_skills = set()

    def overlaps(a_start, a_end, b_start, b_end):
        return not (a_end <= b_start or a_start >= b_end)

    for start, end, canonical, alias in all_matches:
        if any(overlaps(start, end, cs, ce) for cs, ce in claimed):
            continue
        claimed.append((start, end))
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


def semantic_evidence_score(text: str, job_text: str) -> float:
    """
    Compute semantic relevance using project evidence units.

    Each project title/bullet is treated as one evidence unit.
    The Job Description is embedded once.
    The top 3 similarity scores are averaged.

    If fewer than 3 evidence units exist, all available
    evidence units are used.
    """

    if not text or not text.strip():
        return 0.0

    if not job_text or not job_text.strip():
        return 0.0

    model = get_embedding_model()

    # --------------------------------------------------
    # Split into evidence units
    #
    # Project.embedding_text() produces:
    #
    # title
    # bullet 1
    # bullet 2
    # bullet 3
    #
    # So newline is our evidence boundary.
    # --------------------------------------------------

    evidence_units = [
        unit.strip()
        for unit in text.split("\n")
        if unit.strip()
    ]

    if not evidence_units:
        return 0.0

    # --------------------------------------------------
    # Encode all evidence units in ONE batch
    # --------------------------------------------------

    evidence_embeddings = model.encode(
        evidence_units,
        convert_to_tensor=True
    )

    # --------------------------------------------------
    # Encode JD only ONCE
    # --------------------------------------------------

    job_embedding = model.encode(
        job_text,
        convert_to_tensor=True
    )

    # --------------------------------------------------
    # Calculate similarity for every evidence unit
    # --------------------------------------------------

    similarities = util.cos_sim(
        evidence_embeddings,
        job_embedding
    ).squeeze(1)

    scores = similarities.tolist()

    # --------------------------------------------------
    # TOP 3
    # --------------------------------------------------

    scores.sort(reverse=True)

    top_k = min(3, len(scores))

    top_scores = scores[:top_k]

    relevance_score = round(
        (sum(top_scores) / top_k) * 100,
        2
    )

    return relevance_score


def calibrate_semantic_relevance(raw_score: float) -> float:
    """
    Convert raw semantic similarity into calibrated project relevance.
    Uses fixed anchor points with linear interpolation.
    """

    anchors = [
        (10, 10),
        (20, 25),
        (30, 40),
        (40, 55),
        (50, 70),
        (60, 85),
    ]

    # Below the first anchor
    if raw_score <= 10:
        return round(max(0.0, raw_score), 2)

    # Above the last anchor
    if raw_score >= 60:
        return 100.0

    # Linear interpolation between anchor points
    for i in range(len(anchors) - 1):
        x1, y1 = anchors[i]
        x2, y2 = anchors[i + 1]

        if x1 <= raw_score <= x2:
            calibrated_score = y1 + (
                (raw_score - x1) / (x2 - x1)
            ) * (y2 - y1)

            return round(calibrated_score, 2)

    return 0.0


def score_projects_against_jd(projects: list[Project], job_text: str):
    """
    Compare each project independently with the Job Description
    using sentence/evidence-level semantic matching.

    Each project receives a score based on the average of its
    top 3 evidence-unit similarities.
    """

    if not projects:
        return {
            "aggregate_score": 0.0,
            "project_scores": []
        }

    project_scores = []

    for project in projects:

        raw_score = semantic_evidence_score(project.embedding_text(), job_text)

        calibrated_score = calibrate_semantic_relevance(raw_score)

        project_scores.append({"title": project.title, "raw_score": raw_score, "score": calibrated_score})


    # Highest score first
    project_scores.sort(key=lambda x: x["score"], reverse=True)


   # --------------------------------------------------
    # Project aggregate
    # --------------------------------------------------
    # Best project is the base score.
    # Additional projects can provide a bonus if their
    # calibrated relevance is above the threshold.
    #
    # Threshold = 60
    # Maximum bonus per additional project = 5
    # Maximum additional projects considered = 2
    # --------------------------------------------------

    aggregate_score = project_scores[0]["score"]

    threshold = 60
    bonus_cap_score = 85
    max_bonus_per_project = 5

    for project in project_scores[1:3]:
        score = project["score"]

        if score > threshold:
            bonus = (
                (score - threshold)
                / (bonus_cap_score - threshold)
            ) * max_bonus_per_project

            bonus = min(bonus, max_bonus_per_project)

            aggregate_score += bonus

    aggregate_score = round(min(100, aggregate_score), 2)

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
        raw_experience_score = semantic_similarity(resume_content["experience_text"], job_text)

        experience_relevance = calibrate_semantic_relevance(raw_experience_score)

    # ----------------------------------
    # Overall Match Score
    # ----------------------------------

    overall_match_score = round( 0.65 * skill_score + 0.35 * project_relevance, 2)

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
    

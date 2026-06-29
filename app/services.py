from sqlalchemy.orm import Session
from .constants import SKILLS
from . import models
import fitz
from docx import Document
import os


def extract_text_from_file(file):
    file_extension = os.path.splitext(file.filename)[1].lower()

    if file_extension == ".pdf":
        pdf_document = fitz.open(stream=file.file.read(), filetype="pdf")
        text = ""

        for page in pdf_document:
            text += page.get_text()
        
        pdf_document.close()
        return text
    
    elif file_extension == ".docx":
        document = Document(file.file)  
        text = "\n".join(paragraph.text for paragraph in document.paragraphs)
        return text
    
    else:
        raise ValueError("Unsupported file format")


def extract_skills_from_text(text: str):
    if not text:
        return []
    
    text = text.lower()
    found_skills = []

    for skill in SKILLS:
        if skill.lower() in text:
            found_skills.append(skill)

    return found_skills

def match_resume_with_job(db: Session, resume_id: int, job_text: str):
    resume = db.query(models.Resume).filter(models.Resume.id == resume_id).first()

    if not resume:
        return {"error": "Resume not found"}
    
    resume_skills = set(extract_skills_from_text(resume.resume_text))

    job_skills = set(extract_skills_from_text(job_text))

    matched = resume_skills & job_skills
    missing = job_skills - resume_skills
    score = 0

    if job_skills:
        score = round(len(matched) / len(job_skills) * 100,2)

    return {
        "match_score": score,
        "matched_skills": sorted(list(matched)),
        "missing_skills": sorted(list(missing))
    }
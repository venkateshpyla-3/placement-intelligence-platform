from sqlalchemy.orm import Session
from .constants import SKILLS, SECTION_HEADERS
from . import models
import fitz
from docx import Document
import os
import re
import unicodedata


def clean_text(text: str) -> str:
    """
    Basic text cleaning after PDF/DOCX extraction.
    """

    # Normalize line endings
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Normalize Unicode characters
    text = unicodedata.normalize("NFKC", text)

    # Trim whitespace from each line
    lines = [line.strip() for line in text.split("\n")]
    text = "\n".join(lines)

    # Collapse multiple blank lines into a single blank line
    text = re.sub(r"\n{3,}", "\n\n", text)

    # Remove non-printable/control characters
    text = re.sub(r"[\x00-\x08\x0B-\x1F\x7F-\x9F]", "", text)

    return text.strip()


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
    text = text.lower()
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
    found_skills = []

    for skill in SKILLS:
        if skill_present(skill, text):
            found_skills.append(skill)

    return found_skills


#section  parser:

def normalize_header(text: str) -> str:
    """
    Normalize a potential section header so that variations like:
    'SKILLS', 'Skills:', ' Technical   Skills ', 'PROJECTS -'
    are matched consistently.
    """
    text = text.strip().lower()

    # Remove leading non-word characters like bullets/symbols
    text = re.sub(r"^[^\w]+", "", text)

    # Remove trailing punctuation like :, -, |, .
    text = re.sub(r"[:\-\|\.]+$", "", text)

    # Collapse multiple spaces into one
    text = re.sub(r"\s+", " ", text)

    return text


# Precompute normalized aliases once
NORMALIZED_SECTION_HEADERS = {
    section: {normalize_header(alias) for alias in aliases}
    for section, aliases in SECTION_HEADERS.items()
}


def get_section_name(line: str):
    """
    Returns the canonical section name if the line is a recognized section header.
    Otherwise returns None.
    """
    normalized_line = normalize_header(line)

    if not normalized_line:
        return None

    for section, aliases in NORMALIZED_SECTION_HEADERS.items():
        if normalized_line in aliases:
            return section

    return None


def looks_like_heading(line: str, current_section: str) -> bool:
    stripped = line.strip()
    normalized = normalize_header(stripped)

    if not normalized:
        return False

    words = normalized.split()

    if len(words) > 5:
        return False

    # Sentence-like punctuation usually means normal content
    if any(char in stripped for char in [",", ";", "(", ")"]):
        return False

    # "Label: value" lines (e.g. "Databases: MySQL", "Coursework: DSA")
    # are content, not headings — a real heading either has no colon
    # or ends with one ("Achievements:"), it doesn't have text after it.
    if re.search(r":\s*\S", stripped):
        return False

    if stripped.isupper():
        return True

    original_words = stripped.split()
    is_title_case = all(word[:1].isupper() for word in original_words if word)

    if current_section in {"projects", "experience"}:
        if 3 <= len(original_words) <= 4 and is_title_case:
            return True
        return False

    if 1 <= len(original_words) <= 4 and is_title_case:
        return True

    return False


def looks_like_heading(line: str, current_section: str) -> bool:
    """
    Heuristic to detect unknown section headings.

    Rules:
    - Ignore obvious content lines.
    - Treat ALL CAPS lines as headings.
    - Be conservative inside Projects and Experience because
      short title-case lines are usually project names or job titles.
    """

    stripped = line.strip()
    normalized = normalize_header(stripped)

    if not normalized:
        return False

    words = normalized.split()

    # Very long lines are unlikely to be headings
    if len(words) > 5:
        return False

    # Sentence-like punctuation usually indicates normal content
    if any(char in stripped for char in [",", ";", "(", ")"]):
        return False

    # Label-value lines are content, not headings.
    # Examples:
    # Languages: Python, C++
    # Databases: MySQL
    # Coursework: DSA, DBMS
    # Areas of Interest: Machine Learning
    if re.search(r":\s*\S", stripped):
        return False

    # Strong heading signal
    if stripped.isupper():
        return True

    original_words = stripped.split()
    is_title_case = all(word[:1].isupper() for word in original_words if word)

    # Inside Projects/Experience,
    # treat title-case lines as content (project names/job titles).
    if current_section in {"projects", "experience"}:
        return False

    # Outside Projects/Experience,
    # short Title Case lines can reasonably be headings.
    if 1 <= len(original_words) <= 4 and is_title_case:
        return True

    return False


def extract_sections(text: str):
    """
    Split resume text into canonical sections:
    skills, projects, experience, education, others

    Rules:
    - Start in 'others'
    - If a line is a recognized section header, switch current_section
    - If a line looks like some OTHER heading, switch to 'others'
    - Otherwise append the line to the current section
    """
    sections = {section: [] for section in SECTION_HEADERS.keys()}
    current_section = "others"

    for raw_line in text.split("\n"):
        line = raw_line.strip()

        if not line:
            # Preserve one blank line inside the current section
            if sections[current_section] and sections[current_section][-1] != "":
                sections[current_section].append("")
            continue

        detected_section = get_section_name(line)

        if detected_section:
            current_section = detected_section
            continue

        if looks_like_heading(line, current_section):
            current_section = "others"
            continue

        sections[current_section].append(line)

    # Convert lists into strings
    for section in sections:
        sections[section] = "\n".join(sections[section]).strip()

    return sections



#Scoring and matching 

def prepare_resume_content(resume_text: str):
    """
    Parse the resume and prepare reusable text blocks
    for downstream components like skill matching and semantic similarity.
    """
    sections = extract_sections(resume_text)

    skills_text = sections.get("skills", "").strip()
    projects_text = sections.get("projects", "").strip()
    experience_text = sections.get("experience", "").strip()
    education_text = sections.get("education", "").strip()
    others_text = sections.get("others", "").strip()

    # Fallback: if no explicit skills section exists, use full resume text
    if not skills_text:
        skills_text = resume_text

    # Semantic similarity will use projects + experience
    semantic_parts = []
    if projects_text:
        semantic_parts.append(projects_text)
    if experience_text:
        semantic_parts.append(experience_text)

    semantic_text = "\n\n".join(semantic_parts).strip()

    if not semantic_text:
        semantic_text = others_text

    return {
        "sections": sections,
        "skills_text": skills_text,
        "projects_text": projects_text,
        "experience_text": experience_text,
        "education_text": education_text,
        "others_text": others_text,
        "semantic_text": semantic_text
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

    resume_skill_source_parts = []

    if resume_content["skills_text"]:
        resume_skill_source_parts.append(resume_content["skills_text"])

    if resume_content["projects_text"]:
        resume_skill_source_parts.append(resume_content["projects_text"])

    if resume_content["experience_text"]:
        resume_skill_source_parts.append(resume_content["experience_text"])

    resume_skill_source = "\n\n".join(resume_skill_source_parts).strip()

    if not resume_skill_source:
        resume_skill_source = resume.resume_text

    resume_skills = set(extract_skills_from_text(resume_skill_source))

    job_skills = set(extract_skills_from_text(job_text))

    matched_skills = resume_skills & job_skills
    missing_skills = job_skills - resume_skills
    extra_skills = resume_skills - job_skills

    skill_score = 0.0
    if job_skills:
        skill_score = round((len(matched_skills) / len(job_skills)) * 100, 2)

    return {
        "skill_score": skill_score,
        "matched_skills": sorted(list(matched_skills)),
        "missing_skills": sorted(list(missing_skills)),
        "extra_skills": sorted(list(extra_skills))
    }
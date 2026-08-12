import re
import unicodedata

from .constants import SECTION_HEADERS

from dataclasses import dataclass
from typing import Optional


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

    # Lines ending with sentence punctuation are content.
    if stripped.endswith((".", "!", "?")):
        return False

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

    # Build text used for rule-based skill extraction 
    rule_based_parts = []

    if skills_text:
        rule_based_parts.append(skills_text)

    if projects_text:
        rule_based_parts.append(projects_text)

    if experience_text:
        rule_based_parts.append(experience_text)

    rule_based_text = "\n\n".join(rule_based_parts).strip()

    if not rule_based_text:
        rule_based_text = resume_text


    return {
        "sections": sections,
        "skills_text": skills_text,
        "projects_text": projects_text,
        "experience_text": experience_text,
        "education_text": education_text,
        "others_text": others_text,
        "rule_based_text": rule_based_text      
    }


MONTHS = (
    r"Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|"
    r"Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:t|tember)?|"
    r"Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?"
)

DATE_RANGE_RE = re.compile(
    rf"""
    (?:(?:{MONTHS})\.?\s*\d{{4}}|\d{{4}})
    \s*[-–—]\s*
    (?:(?:{MONTHS})\.?\s*\d{{4}}|
       \d{{4}}|
       Present|
       Current|
       Ongoing)
    """,
    re.IGNORECASE | re.VERBOSE,
)

SINGLE_DATE_RE = re.compile(
    rf"(?:{MONTHS})\.?\s*\d{{4}}|\b\d{{4}}\b",
    re.IGNORECASE,)

CONTENT_BULLET_RE = r"[∗•●▪◦‣⁃§·o○]"
TITLE_MARKER_RE = r"[–—-]"


def is_date_line(line: str) -> bool:
    """
    True if the line is essentially just a date (range or single date).
    """

    stripped = line.strip()

    if not stripped:
        return False

    match = DATE_RANGE_RE.search(stripped)

    if match and len(match.group(0)) >= 0.6 * len(stripped):
        return True

    match = SINGLE_DATE_RE.search(stripped)

    if match and len(match.group(0)) >= 0.6 * len(stripped):
        return True

    return False


def strip_marker(line: str) -> str:
    return re.sub(
        rf"^\s*(?:{TITLE_MARKER_RE}|{CONTENT_BULLET_RE}|\*)+\s*",
        "",
        line,
    ).strip()


_LEADING_MARKER_RE = re.compile(
    rf"^\s*({CONTENT_BULLET_RE}|{TITLE_MARKER_RE}|\*)"
)


def leading_marker(line: str) -> Optional[str]:
    m = _LEADING_MARKER_RE.match(line)
    return m.group(1) if m else None


def looks_like_bullet_content(line: str) -> bool:
    return bool(
        re.match(
            rf"^\s*(?:{CONTENT_BULLET_RE}|\*)\s+",
            line.strip(),
        )
    )


def dominant_marker(lines: list[str]) -> Optional[str]:
    counts = {}

    for line in lines:

        marker = leading_marker(line)

        if marker is not None:
            counts[marker] = counts.get(marker, 0) + 1

    if not counts:
        return None

    return max(counts, key=counts.get)


@dataclass
class Project:
    title: str
    duration: Optional[str]
    description: str
    raw: str

    def embedding_text(self) -> str:
        """
        Text used for semantic matching.
        """
        return f"{self.title}. {self.description}".strip()
    

def build_projects(lines: list[str], start_indices: list[int],) -> list[Project]:

    projects = []

    for idx, start in enumerate(start_indices):

        end = (
            start_indices[idx + 1]
            if idx + 1 < len(start_indices)
            else len(lines)
        )

        block = lines[start:end]

        if not block:
            continue

        title = strip_marker(block[0])

        duration = None
        body_start = 1

        if len(block) > 1 and is_date_line(block[1]):
            duration = block[1].strip()
            body_start = 2

        # --------------------------------------------------
        # Group wrapped PDF lines into complete bullets
        # --------------------------------------------------

        body = []
        current_bullet = ""

        for line in block[body_start:]:

            cleaned = line.strip()

            if not cleaned:
                continue

            # New bullet
            if cleaned.startswith(("–", "-", "•", "∗", "*")):

                if current_bullet:
                    body.append(current_bullet.strip())

                current_bullet = strip_marker(cleaned)

            else:
                # Continuation of previous bullet
                if current_bullet:
                    current_bullet += " " + cleaned
                else:
                    current_bullet = cleaned

        # Save final bullet
        if current_bullet:
            body.append(current_bullet.strip())

        description = "\n".join(body)

        projects.append(
            Project(
                title=title,
                duration=duration,
                description=description,
                raw="\n".join(block),
            )
        )

    return projects

def split_projects(project_text: str) -> list[Project]:

    if not project_text.strip():
        return []

    lines = [
        line.rstrip()
        for line in project_text.split("\n")
        if line.strip()
    ]

    if not lines:
        return []

    # -----------------------------
    # Pass 1 : Date adjacency
    # -----------------------------
    date_indices = [0]

    for i in range(1, len(lines)):

        next_is_date = (
            i + 1 < len(lines)
            and is_date_line(lines[i + 1])
        )

        if next_is_date and not looks_like_bullet_content(lines[i]):
            date_indices.append(i)

    date_indices = sorted(set(date_indices))

    if len(date_indices) > 1:
        return build_projects(lines, date_indices)

    # -----------------------------
    # Pass 2 : Marker analysis
    # -----------------------------
    dominant = dominant_marker(lines[1:])

    marker_indices = [0]

    for i in range(1, len(lines)):

        marker = leading_marker(lines[i])

        if marker is not None and marker != dominant:
            marker_indices.append(i)

    marker_indices = sorted(set(marker_indices))

    if len(marker_indices) > 1:
        return build_projects(lines, marker_indices)

    # -----------------------------
    # Pass 3 : Treat everything as one project
    # -----------------------------
    return build_projects(lines, [0])
    
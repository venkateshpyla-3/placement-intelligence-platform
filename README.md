# RoleSight

**AI-Powered Career & Hiring Intelligence**

RoleSight is a web platform that helps candidates understand their resume–job fit and enables recruiters to screen and rank multiple candidates against a job description.

## Screenshots

### Mode Selection

![Mode Selection](screenshots/mode-selection.png)

### User Profile

![User Profile](screenshots/user-profile.png)

### Career Analysis

![Career Analysis](screenshots/match-analysis.png)

### Candidate Screening

![Candidate Screening](screenshots/screening-results.png)

## Features

### Career Analysis

Analyze a resume against a job description and get:

* Overall match score
* Skill, project, and experience relevance
* Matched, missing, and extra skills
* Project-level relevance scores
* Most relevant project
* Strengths and areas for improvement

Resumes and job descriptions can be provided as text or uploaded as PDF/DOCX files.

### AI Career Assistant

Generate actionable guidance based on the analysis, including:

* Learning paths
* Learning resources
* Skill revision
* Interview preparation
* Project ideas
* Resume optimization

### Candidate Screening

Recruiters can upload one job description and screen up to **10 resumes**.

Candidates are analyzed, scored, and ranked based on their overall match score. Each candidate also receives detailed skill, project, and experience analysis.

Screening results can be exported to Excel for filtering, comparison, and sharing.

## How It Works

### Career Analysis

```text
Resume + Job Description
          ↓
   Resume Processing
          ↓
 Skill & Semantic Analysis
          ↓
   Relevance Scoring
          ↓
 Match Analysis + Feedback
          ↓
    AI Career Guidance
```

### Candidate Screening

```text
Job Description + Multiple Resumes
                ↓
         Resume Processing
                ↓
        Candidate Analysis
                ↓
          Score & Ranking
                ↓
       Review / Excel Export
```

## Matching & Scoring

RoleSight combines rule-based skill matching with semantic similarity analysis.

* **Skill Score:** Measures the percentage of job-description skills detected in the resume.
* **Project Relevance:** Compares individual projects with the job description using Sentence Transformer embeddings and cosine similarity. The top three evidence-unit similarities are used to calculate project relevance.
* **Experience Relevance:** Uses semantic similarity to evaluate the relevance of the candidate's experience to the job description.
* **Overall Match Score:** Combines skill score and project relevance, with additional experience credit when relevant experience is present.

The system also identifies matched, missing, and extra skills and highlights the most relevant project.

## Tech Stack

### Backend

* Python
* FastAPI
* SQLAlchemy
* PostgreSQL
* PyMuPDF
* python-docx

### Frontend

* React
* Vite
* Tailwind CSS
* Axios
* React Markdown

### AI / ML

* Sentence Transformers
* PyTorch
* Google GenAI

### Export

* openpyxl

## Project Structure

```text
RoleSight/
├── app/
├── frontend/
├── screenshots/
├── requirements.txt
└── README.md
```

## Local Setup

### Backend

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Configure the required environment variables for PostgreSQL and Google GenAI in a `.env` file.

**Do not commit `.env` or API keys to GitHub.**

## Current Limitations

* Candidate screening supports up to 10 resumes per batch.
* AI-generated guidance depends on the quality and completeness of the provided resume and job description.
* Results are intended to support human decision-making rather than replace it.

## Future Improvements

* Asynchronous processing for larger batches
* Persistent screening history
* Recruiter dashboards
* Authentication and role-based access
* Larger-scale candidate screening

## Project Goal

RoleSight combines **software engineering, NLP, semantic similarity, and generative AI** to build a practical resume analysis and candidate screening system.

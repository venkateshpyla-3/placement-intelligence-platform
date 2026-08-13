from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from .database import engine, SessionLocal
from . import models , crud, schemas, services

from fastapi import UploadFile, File, Form
from typing import Optional, Annotated

from contextlib import asynccontextmanager
from .ai_models import load_embedding_model

from .ai_services import *

from fastapi.responses import StreamingResponse
from openpyxl import Workbook
from io import BytesIO

from fastapi.middleware.cors import CORSMiddleware

import time

models.Base.metadata.create_all(bind=engine)

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting Placement Intelligence Platform...")

    load_embedding_model()

    print("Application is ready.")

    yield

    print("Shutting down application...")


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://localhost:5173",
    "https://rolesight-six.vercel.app",
    "https://rolesight-ngrre20qd-role-sight.vercel.app",
],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "Welcome to the Placement Intelligence Project!"}

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()  

@app.post("/users/")
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db=db, user=user)


@app.get("/users/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    return crud.get_user_by_id(db=db, user_id=user_id)

@app.put("/users/{user_id}")
def update_user(user_id:int,user: schemas.UserUpdate, db: Session = Depends(get_db)):
    return crud.update_user(db=db, user_id=user_id, user=user)

@app.delete("/users/{user_id}")
def delete_user(user_id:int, db: Session = Depends(get_db)):
    return crud.delete_user(db=db,user_id=user_id)

@app.post("/users/{user_id}/resumes/")
def create_resume(user_id:int, resume: schemas.ResumeCreate, db: Session = Depends(get_db)):
    return crud.create_resume(db=db,user_id=user_id,resume=resume)

@app.get("/users/{user_id}/resumes/")
def get_user_resumes(user_id:int, db: Session = Depends(get_db)):
    return crud.get_user_resumes(db=db,user_id=user_id)


@app.post("/resumes/{resume_id}/upload-file/")
def upload_resume_file(resume_id: int, file: UploadFile = File(..., description = "Upload PDF or DOCX"), db: Session = Depends(get_db)):
    text = services.extract_text_from_file(file)
    crud.save_resume_text(db=db, resume_id=resume_id, resume_text=text)

    return {
        "message": "Resume uploaded successfully."
    }

@app.post("/resumes/{resume_id}/match/")
def match_resume(resume_id: int, job_text: Optional[str] = Form(None),
                job_file: Optional[UploadFile] = File(None), db: Session = Depends(get_db)):
    if job_file:
        job_text = services.extract_text_from_file(job_file)
    elif not job_text:
        return {"error": "Please provide either job text or upload a PDF/DOCX file."}
    
    result = services.match_resume_with_job( db=db, resume_id=resume_id, job_text=job_text)

    return {
        **result,
        "job_description": job_text
    }


@app.post("/batch-match/")
def batch_match(job_text: Optional[str] = Form(None), job_file: Optional[UploadFile] = File(None), resume_files: list[UploadFile] = File(...)):

    if job_file:

        job_text = services.extract_text_from_file(job_file)

    elif not job_text:

        raise HTTPException(
            status_code=400,
            detail="Please provide a job description or upload a PDF/DOCX file."
        )
    
    if len(resume_files) > 10:
        raise HTTPException(
            status_code=400,
            detail="Maximum 10 resumes are allowed.")

    start_time = time.perf_counter()
    
    results = []

    errors = []

    for file in resume_files:

        try:
            resume_text = services.extract_text_from_file(file)
            result = services.analyze_resume_text( resume_text, job_text, file.filename, include_feedback=False)

            if "error" in result:
                errors.append({
                    "filename": file.filename,
                    "reason": result["error"]
                })
                continue

            results.append(result)

        except Exception as e:

            errors.append({"filename": file.filename, "reason": str(e)})

    results.sort(key=lambda x: x["analysis"]["overall_match_score"], reverse=True)

    for rank, candidate in enumerate(results, start=1):
        candidate["rank"] = rank

    end_time = time.perf_counter()

    processing_time = round(end_time - start_time, 2)

    return {
        "total_uploaded": len(resume_files),
        "processed_resumes": len(results),
        "failed_resumes": len(errors),
        "processing_time_seconds": processing_time,
        "results": results,
        "errors": errors
    }

#Export Excel

@app.post("/batch-match/export/")
def export_batch_results(results: dict):

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Screening Results"

    # ---------------- Summary ----------------

    sheet["A1"] = "RoleSight — Candidate Screening Results"

    sheet["A3"] = "Total Uploaded"
    sheet["B3"] = results.get("total_uploaded", 0)

    sheet["A4"] = "Processed"
    sheet["B4"] = results.get("processed_resumes", 0)

    sheet["A5"] = "Failed"
    sheet["B5"] = results.get("failed_resumes", 0)

    sheet["A6"] = "Processing Time"
    sheet["B6"] = f'{results.get("processing_time_seconds", 0)} seconds'

    # ---------------- Table Headers ----------------

    header_row = 8

    headers = [
        "Rank",
        "Resume",
        "Overall Score",
        "Skill Score",
        "Project Score",
        "Experience Score",
        "Top Project",
        "Top Project Score",
        "Matched Skills",
        "Missing Skills",
        "Extra Skills",
        "Status"
    ]

    for column, header in enumerate(headers, start=1):
        sheet.cell(
            row=header_row,
            column=column,
            value=header
        )

    # ---------------- Candidate Results ----------------

    row = header_row + 1

    for candidate in results.get("results", []):

        analysis = candidate.get("analysis", {})

        project_scores = analysis.get(
            "project_scores",
            []
        )

        top_project_title = ""
        top_project_score = ""

        if project_scores:

            top_project = max(
                project_scores,
                key=lambda project: project.get("score", 0)
            )

            top_project_title = top_project.get(
                "title",
                ""
            )

            top_project_score = top_project.get(
                "score",
                ""
            )

        sheet.cell(
            row=row,
            column=1,
            value=candidate.get("rank")
        )

        sheet.cell(
            row=row,
            column=2,
            value=candidate.get("filename")
        )

        sheet.cell(
            row=row,
            column=3,
            value=analysis.get(
                "overall_match_score"
            )
        )

        sheet.cell(
            row=row,
            column=4,
            value=analysis.get(
                "skill_score"
            )
        )

        sheet.cell(
            row=row,
            column=5,
            value=analysis.get(
                "project_relevance"
            )
        )

        sheet.cell(
            row=row,
            column=6,
            value=analysis.get(
                "experience_relevance"
            )
        )

        sheet.cell(
            row=row,
            column=7,
            value=top_project_title
        )

        sheet.cell(
            row=row,
            column=8,
            value=top_project_score
        )

        sheet.cell(
            row=row,
            column=9,
            value=", ".join(
                analysis.get(
                    "matched_skills",
                    []
                )
            )
        )

        sheet.cell(
            row=row,
            column=10,
            value=", ".join(
                analysis.get(
                    "missing_skills",
                    []
                )
            )
        )

        sheet.cell(
            row=row,
            column=11,
            value=", ".join(
                analysis.get(
                    "extra_skills",
                    []
                )
            )
        )

        sheet.cell(
            row=row,
            column=12,
            value="Processed"
        )

        row += 1

    # ---------------- Failed Files ----------------

    for error in results.get("errors", []):

        sheet.cell(
            row=row,
            column=2,
            value=error.get("filename")
        )

        sheet.cell(
            row=row,
            column=11,
            value=error.get("reason")
        )

        sheet.cell(
            row=row,
            column=12,
            value="Failed"
        )

        row += 1

    # ---------------- Formatting ----------------

    for column in sheet.columns:

        max_length = 0

        column_letter = column[0].column_letter

        for cell in column:

            if cell.value is not None:

                max_length = max(
                    max_length,
                    len(str(cell.value))
                )

        sheet.column_dimensions[
            column_letter
        ].width = min(
            max_length + 2,
            50
        )

    # Freeze header row
    sheet.freeze_panes = "A9"

    # Enable filtering
    sheet.auto_filter.ref = (
        f"A8:L{row - 1}"
    )

    # ---------------- Create Excel File ----------------

    output = BytesIO()

    workbook.save(output)

    output.seek(0)

    return StreamingResponse(
        output,
        media_type=(
            "application/vnd.openxmlformats-officedocument."
            "spreadsheetml.sheet"
        ),
        headers={
            "Content-Disposition":
                'attachment; filename="RoleSight_Screening_Results.xlsx"'
        }
    )

#--AI Services

@app.post("/ai/learning-path")
def generate_learning_path(request: schemas.LearningPathRequest):

    skill = request.skill.strip()

    if not skill:
        raise HTTPException(
            status_code=400,
            detail="Skill cannot be empty"
        )

    prompt = build_learning_path_prompt(skill)

    learning_path = generate_ai_response(prompt)

    return {
        "skill": skill,
        "learning_path": learning_path
    }


@app.post("/ai/learning-resources")
def generate_learning_resources(request: schemas.LearningResourcesRequest):

    skill = request.skill.strip()

    if not skill:
        raise HTTPException(
            status_code=400,
            detail="Skill cannot be empty"
        )

    prompt = build_learning_resources_prompt(skill)

    resources = generate_ai_response(prompt)

    return {
        "skill": skill,
        "learning_resources": resources
    }


@app.post("/ai/skill-revision")
def generate_skill_revision(request: schemas.SkillRevisionRequest):

    skill = request.skill.strip()

    if not skill:
        raise HTTPException(
            status_code=400,
            detail="Skill cannot be empty"
        )

    prompt = build_skill_revision_prompt(skill)

    revision = generate_ai_response(prompt)

    return {
        "skill": skill,
        "revision": revision
    }


@app.post("/ai/interview-preparation")
def generate_interview_preparation(request: schemas.InterviewPreparationRequest):
    skill = request.skill.strip()
    job_description = request.job_description.strip()

    if not skill:
        raise HTTPException(
            status_code=400,
            detail="Skill cannot be empty"
        )

    if not job_description:
        raise HTTPException(
            status_code=400,
            detail="Job description cannot be empty"
        )

    prompt = build_interview_preparation_prompt(
        skill,
        job_description
    )

    preparation = generate_ai_response(prompt)

    return {
        "skill": skill,
        "interview_preparation": preparation
    }


@app.post("/ai/project-ideas")
def generate_project_ideas(
    request: schemas.ProjectIdeasRequest
):
    job_description = request.job_description.strip()

    if not job_description:
        raise HTTPException(
            status_code=400,
            detail="Job description cannot be empty"
        )

    prompt = build_project_ideas_prompt(
        matched_skills=request.matched_skills,
        missing_skills=request.missing_skills,
        extra_skills=request.extra_skills,
        job_description=job_description
    )

    project_ideas = generate_ai_response(prompt)

    return {
        "project_ideas": project_ideas
    }


@app.post("/ai/resume-optimization")
def generate_resume_optimization(
    request: schemas.ResumeOptimizationRequest,
    db: Session = Depends(get_db)
):
    # Get resume from database
    resume = db.query(models.Resume).filter(
        models.Resume.id == request.resume_id
    ).first()

    if not resume:
        raise HTTPException(
            status_code=404,
            detail="Resume not found"
        )

    if not resume.resume_text or not resume.resume_text.strip():
        raise HTTPException(
            status_code=400,
            detail="Resume text is empty"
        )

    job_description = request.job_description.strip()

    if not job_description:
        raise HTTPException(
            status_code=400,
            detail="Job description cannot be empty"
        )

    prompt = build_resume_optimization_prompt(
        resume_text=resume.resume_text,
        job_description=job_description,
        analysis=request.analysis
    )

    optimization = generate_ai_response(prompt)

    return {
        "resume_optimization": optimization
    }
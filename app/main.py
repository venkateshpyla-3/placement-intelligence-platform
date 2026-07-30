from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from .database import engine, SessionLocal
from . import models , crud, schemas, services

from fastapi import UploadFile, File, Form
from typing import Optional

from contextlib import asynccontextmanager
from .ai_models import load_embedding_model

models.Base.metadata.create_all(bind=engine)

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting Placement Intelligence Platform...")

    load_embedding_model()

    print("Application is ready.")

    yield

    print("Shutting down application...")


app = FastAPI(lifespan=lifespan)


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
    
    return services.match_resume_with_job(db=db, resume_id=resume_id, job_text=job_text)


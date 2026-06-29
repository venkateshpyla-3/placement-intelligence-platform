from sqlalchemy.orm import Session
from . import models, schemas


def create_user(db: Session, user: schemas.UserCreate):

    db_user = models.User(
        name =user.name,
        email=user.email,
        target_role=user.target_role
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user

def get_user_by_id(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()


def update_user(db:Session, user_id: int, user: schemas.UserUpdate):

    db_user = db.query(models.User).filter(models.User.id == user_id).first()

    if not db_user:
        return None
    
    db_user.name = user.name
    db_user.email = user.email
    db_user.target_role = user.target_role

    db.commit()
    db.refresh(db_user)

    return db_user


def delete_user(db:Session, user_id:int):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()

    if not db_user:
        return None
    
    db.delete(db_user)
    db.commit()

    return {"message": f"User with id {user_id} has been deleted successfully."}


def create_resume(db: Session, resume: schemas.ResumeCreate, user_id: int):
    db_resume = models.Resume(file_name=resume.file_name, user_id=user_id)

    db.add(db_resume)
    db.commit()
    db.refresh(db_resume)

    return db_resume

def get_user_resumes(db: Session, user_id:int):
    return db.query(models.Resume).filter(models.Resume.user_id == user_id).all()

def save_resume_text(db: Session, resume_id: int, resume_text: str):
    resume = db.query(models.Resume).filter(models.Resume.id == resume_id).first()

    if not resume:
        return None
    
    resume.resume_text = resume_text
    db.commit()
    db.refresh(resume) 
    return resume





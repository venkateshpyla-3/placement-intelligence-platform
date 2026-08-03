from pydantic import BaseModel

class UserBase(BaseModel):
    name: str
    email: str
    target_role: str

class UserCreate(UserBase):
    pass

class UserUpdate(UserBase):
    pass

class UserUpdate(BaseModel):
    name: str
    email: str
    target_role: str

class ResumeCreate(BaseModel):    
    file_name: str


#AI MODELS

class LearningPathRequest(BaseModel):
    skill: str

class LearningResourcesRequest(BaseModel):
    skill: str

class SkillRevisionRequest(BaseModel):
    skill: str

class InterviewPreparationRequest(BaseModel):
    skill: str
    job_description: str

class ProjectIdeasRequest(BaseModel):
    matched_skills: list[str]
    missing_skills: list[str]
    extra_skills: list[str]
    job_description: str

class ResumeOptimizationRequest(BaseModel):
    resume_text: str
    job_description: str
    analysis: dict
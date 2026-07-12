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



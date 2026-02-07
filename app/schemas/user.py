from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from typing import Optional

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    resume_link: Optional[str] = None
    
class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    email: EmailStr
    resume_link: Optional[str]
    created_at: datetime

    class Config:
        orm_mode = True

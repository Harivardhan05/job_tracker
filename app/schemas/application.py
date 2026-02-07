from pydantic import BaseModel
from datetime import datetime


class ApplicationCreate(BaseModel):
    job_id: int
    status: str


class ApplicationResponse(BaseModel):
    id: int
    job_id: int
    status: str
    applied_date: datetime

    class Config:
        orm_mode = True

from pydantic import BaseModel, EmailStr


class ReferralCreate(BaseModel):
    company_id: int
    referrer_email: EmailStr


class ReferralResponse(BaseModel):
    id: int
    company_id: int
    referrer_email: EmailStr
    status: str

    class Config:
        orm_mode = True

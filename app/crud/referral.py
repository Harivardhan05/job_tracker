from sqlalchemy.orm import Session
from app.db import models
from app.schemas.referral import ReferralCreate


def create_referral(db: Session, user_id: int, ref_data: ReferralCreate):
    referral = models.Referral(
        requester_id=user_id,
        company_id=ref_data.company_id,
        referrer_email=ref_data.referrer_email
    )
    db.add(referral)
    db.commit()
    db.refresh(referral)
    return referral

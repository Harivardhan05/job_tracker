from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.api.deps import get_current_user
from app.schemas.referral import ReferralCreate
from app.crud.referral import create_referral

router = APIRouter(prefix="/referrals", tags=["Referrals"])


@router.post("/")
def add_referral(
    ref_data: ReferralCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return create_referral(db, current_user.id, ref_data)

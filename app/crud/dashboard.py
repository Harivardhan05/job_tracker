from sqlalchemy.orm import Session
from sqlalchemy import func

from app.db import models


def get_dashboard_stats(db: Session, user_id: int):
    total_apps = db.query(func.count(models.Application.id)).filter(
        models.Application.user_id == user_id
    ).scalar()

    status_counts = (
        db.query(models.Application.status, func.count())
        .filter(models.Application.user_id == user_id)
        .group_by(models.Application.status)
        .all()
    )

    referrals_count = db.query(func.count(models.Referral.id)).filter(
        models.Referral.requester_id == user_id
    ).scalar()

    recent_apps = (
        db.query(models.Application)
        .filter(models.Application.user_id == user_id)
        .order_by(models.Application.id.desc())
        .limit(5)
        .all()
    )

    return {
        "total_applications": total_apps,
        "status_breakdown": dict(status_counts),
        "total_referrals": referrals_count,
        "recent_applications": recent_apps
    }

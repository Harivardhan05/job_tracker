from sqlalchemy.orm import Session
from app.db import models
from app.schemas.application import ApplicationCreate
from fastapi import HTTPException, status
from app.core.constants import APPLICATION_STATUSES, ALLOWED_TRANSITIONS


def create_application(db: Session, user_id: int, app_data: ApplicationCreate):
    application = models.Application(
        user_id=user_id,
        job_id=app_data.job_id,
        status=app_data.status
    )
    db.add(application)
    db.commit()
    db.refresh(application)
    return application


from sqlalchemy import desc, asc
from app.db import models


def get_applications_by_user(
    db: Session,
    user_id: int,
    page: int,
    limit: int,
    status: str | None,
    sort: str
):
    query = db.query(models.Application).filter(
        models.Application.user_id == user_id
    )

    # Filtering
    if status:
        query = query.filter(models.Application.status == status)

    # Sorting
    if sort == "asc":
        query = query.order_by(asc(models.Application.id))
    else:
        query = query.order_by(desc(models.Application.id))

    # Pagination
    offset = (page - 1) * limit

    applications = query.offset(offset).limit(limit).all()

    total = query.count()

    return {
        "page": page,
        "limit": limit,
        "total": total,
        "results": applications
    }


def update_application_status(db, application, new_status: str):
    if new_status not in APPLICATION_STATUSES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid application status"
        )

    current_status = application.status

    if new_status not in ALLOWED_TRANSITIONS[current_status]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Cannot move from {current_status} to {new_status}"
        )

    application.status = new_status
    db.commit()
    db.refresh(application)
    return application

def get_user_application(db: Session, application_id: int, user_id: int):
    application = (
        db.query(models.Application)
        .filter(
            models.Application.id == application_id,
            models.Application.user_id == user_id
        )
        .first()
    )

    if not application:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Application not found"
        )

    return application

def update_application_status(db: Session, application, new_status: str):
    if new_status not in APPLICATION_STATUSES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid application status"
        )

    current_status = application.status

    if new_status not in ALLOWED_TRANSITIONS[current_status]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Cannot move from {current_status} to {new_status}"
        )

    application.status = new_status
    db.commit()
    db.refresh(application)

    return application
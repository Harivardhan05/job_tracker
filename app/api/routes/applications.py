from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.api.deps import get_current_user
from app.schemas.application import ApplicationCreate
from app.crud.application import create_application, get_applications_by_user
from app.crud.application import get_user_application, update_application_status
router = APIRouter(prefix="/applications", tags=["Applications"])


@router.post("/")
def add_application(
    app_data: ApplicationCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return create_application(db, current_user.id, app_data)


@router.get("/")
def list_applications(
    page: int = 1,
    limit: int = 10,
    status: str | None = None,
    sort: str = "desc",
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return get_applications_by_user(
        db=db,
        user_id=current_user.id,
        page=page,
        limit=limit,
        status=status,
        sort=sort
    )


@router.patch("/{application_id}/status")
def change_status(
    application_id: int,
    new_status: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    application = get_user_application(db, application_id, current_user.id)
    return update_application_status(db, application, new_status)

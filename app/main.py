from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.core.config import settings
from app.api.routes import health, auth, applications, referrals, dashboard
from app.db.database import engine
from app.db import models

app = FastAPI(title=settings.APP_NAME)


app.include_router(health.router, prefix="/api")
app.include_router(auth.router, prefix="/api")
app.include_router(applications.router, prefix="/api")
app.include_router(referrals.router, prefix="/api")
app.include_router(dashboard.router, prefix="/api")


templates = Jinja2Templates(directory="frontend/templates")
app.mount("/static", StaticFiles(directory="frontend/static"), name="static")

# Database startup

@app.on_event("startup")
def startup():
    models.Base.metadata.create_all(bind=engine)

# Frontend routes

@app.get("/", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse(
        "index.html", {"request": request}
    )

@app.get("/dashboard", response_class=HTMLResponse)
def dashboard_page(request: Request):
    return templates.TemplateResponse(
        "dashboard.html", {"request": request}
    )
